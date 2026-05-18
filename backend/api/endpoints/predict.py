from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import math
import joblib
import pandas as pd
import os
from datetime import datetime 

from core.database import get_db
from schemas.order import OrderPredictRequest, OrderPredictResponse
from crud import geo, order
from models.user import Customer, Seller

router = APIRouter()

# ==============================================================
# ĐÃ THÊM: KHỐI NẠP MÔ HÌNH AI (Bắt buộc phải có ở đầu file)
# ==============================================================
# Lấy thư mục hiện tại của file predict.py
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# Lấy thư mục cha (thư mục backend)
BACKEND_DIR = os.path.dirname(os.path.dirname(CURRENT_DIR))
# Trỏ đến file model nằm trong thư mục backend
MODEL_PATH = os.path.join(BACKEND_DIR, "xgboost_eta_model.joblib")

try:
    xgb_model = joblib.load(MODEL_PATH)
    print(">>> ĐÃ NẠP MÔ HÌNH XGBOOST THÀNH CÔNG! <<<")
except Exception as e:
    xgb_model = None
    print(f">>> THẤT BẠI khi nạp mô hình XGBoost: {e} <<<")
# ==============================================================

# --- HÀM TIỆN ÍCH: Tính khoảng cách Haversine ---
def calculate_haversine(lat1, lon1, lat2, lon2):
    R = 6371.0 # Bán kính trái đất (km)
    dLat = math.radians(lat2 - lat1)
    dLon = math.radians(lon2 - lon1)
    a = math.sin(dLat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dLon / 2)**2
    return R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a)))

@router.post("/", response_model=OrderPredictResponse, status_code=201)
def predict_and_create_order(request: OrderPredictRequest, db: Session = Depends(get_db)):
    # 1. Kiểm tra Seller và Customer có tồn tại không
    seller = db.query(Seller).filter(Seller.seller_id == request.seller_id.strip()).first()
    customer = db.query(Customer).filter(Customer.customer_id == request.customer_id.strip()).first()
    
    # In thẳng ra Terminal để "soi" xem code có nhận đúng ID không
    print(f"==== DEBUG INFO ====")
    print(f"Seller ID nhận được: '{request.seller_id}' -> Kết quả DB: {seller}")
    print(f"Customer ID nhận được: '{request.customer_id}' -> Kết quả DB: {customer}")
    
    # Tách riêng 2 lỗi ra để báo chính xác thằng nào biến mất
    if not seller:
        raise HTTPException(status_code=404, detail=f"Không tìm thấy SELLER ID: {request.seller_id}")
    if not customer:
        raise HTTPException(status_code=404, detail=f"Không tìm thấy CUSTOMER ID: {request.customer_id}")

    # 2. Lấy tọa độ để tính khoảng cách
    seller_coords = geo.get_coordinates_by_zip(db, seller.seller_zip_code_prefix)
    customer_coords = geo.get_coordinates_by_zip(db, customer.customer_zip_code_prefix)
    
    distance = 0.0
    if seller_coords and customer_coords:
        distance = calculate_haversine(seller_coords[0], seller_coords[1], customer_coords[0], customer_coords[1])

    # 3. Lấy trọng lượng sản phẩm
    weight = order.get_product_weight(db, request.product_id)

    # 4. CHẠY MÔ HÌNH MACHINE LEARNING (Thực tế)
    if xgb_model is not None:
        # Lấy ngày trong tuần hiện tại (0=Monday, 6=Sunday trong Python. MySQL là 1=Sun, 7=Sat)
        current_day_of_week = (datetime.now().weekday() + 2) 
        if current_day_of_week == 8: current_day_of_week = 1
        
        # Bổ sung đủ 3 biến để không bị lỗi Shape Mismatch
        X_input = pd.DataFrame({
            'distance_km': [distance],
            'product_weight_g': [weight],
            'day_of_week': [current_day_of_week]
        })
        ai_prediction = xgb_model.predict(X_input)[0]
        estimated_days = max(1.0, float(ai_prediction))
    else:
        estimated_days = 2.5 + (distance * 0.001) + (weight * 0.0005)

    # 5. Ghi vào Database qua Transaction
    try:
        new_order = order.create_predicted_order(
            db=db,
            customer_id=request.customer_id,
            seller_id=request.seller_id,
            product_id=request.product_id,
            estimated_days=estimated_days
        )
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Lỗi ghi CSDL: {str(e)}")

    # 6. Trả kết quả về cho Frontend
    return OrderPredictResponse(
        order_id=new_order.order_id,
        distance_km=round(distance, 2),
        product_weight_g=weight,
        estimated_days=round(estimated_days, 1), 
        estimated_delivery_date=new_order.order_estimated_delivery_date
    )