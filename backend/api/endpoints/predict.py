from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import math

from core.database import get_db
from schemas.order import OrderPredictRequest, OrderPredictResponse
from crud import geo, order
from models.user import Customer, Seller

router = APIRouter()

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
    seller = db.query(Seller).filter(Seller.seller_id == request.seller_id).first()
    customer = db.query(Customer).filter(Customer.customer_id == request.customer_id).first()
    
    if not seller or not customer:
        raise HTTPException(status_code=404, detail="Không tìm thấy Seller hoặc Customer trong CSDL.")

    # 2. Lấy tọa độ để tính khoảng cách
    seller_coords = geo.get_coordinates_by_zip(db, seller.seller_zip_code_prefix)
    customer_coords = geo.get_coordinates_by_zip(db, customer.customer_zip_code_prefix)
    
    distance = 0.0
    if seller_coords and customer_coords:
        distance = calculate_haversine(seller_coords[0], seller_coords[1], customer_coords[0], customer_coords[1])

    # 3. Lấy trọng lượng sản phẩm
    weight = order.get_product_weight(db, request.product_id)

    # 4. CHẠY MÔ HÌNH MACHINE LEARNING (Giả lập)
    # Lộ trình tiếp theo: X = [distance, weight] -> model.predict(X)
    mock_estimated_days = 2.5 + (distance * 0.001) + (weight * 0.0005)

    # 5. Ghi vào Database qua Transaction
    try:
        new_order = order.create_predicted_order(
            db=db,
            customer_id=request.customer_id,
            seller_id=request.seller_id,
            product_id=request.product_id,
            estimated_days=mock_estimated_days
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi ghi CSDL: {str(e)}")

    # 6. Trả kết quả về cho Frontend
    return OrderPredictResponse(
        order_id=new_order.order_id,
        distance_km=round(distance, 2),
        product_weight_g=weight,
        estimated_days=round(mock_estimated_days, 1),
        estimated_delivery_date=new_order.order_estimated_delivery_date
    )