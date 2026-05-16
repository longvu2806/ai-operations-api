from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

# --- REQUEST: Chiều từ Web gửi xuống ---
class OrderPredictRequest(BaseModel):
    # Bắt buộc phải có 3 mã này để query lấy tọa độ và thông tin sản phẩm
    seller_id: str = Field(..., min_length=5, description="Mã người bán")
    customer_id: str = Field(..., min_length=5, description="Mã khách hàng")
    product_id: str = Field(..., min_length=5, description="Mã sản phẩm")

# --- RESPONSE: Chiều từ Backend trả lên ---
class OrderPredictResponse(BaseModel):
    status: str = Field(default="success")
    order_id: str = Field(..., description="Mã đơn hàng mới vừa được INSERT vào DB")
    
    # Các features trích xuất được (Rất tốt để show lên UI cho hội đồng thấy Backend làm việc thế nào)
    distance_km: float = Field(..., description="Khoảng cách Haversine tính toán được")
    product_weight_g: float = Field(..., description="Trọng lượng sản phẩm lấy từ DB")
    
    # Kết quả Model
    estimated_days: float = Field(..., description="Số ngày dự kiến giao hàng (Output của XGBoost)")
    estimated_delivery_date: datetime = Field(..., description="Ngày giao dự kiến cụ thể")

# --- (Tùy chọn) Schema chuẩn để đọc thông tin 1 Đơn hàng từ DB lên ---
class OrderDetail(BaseModel):
    order_id: str
    order_status: str
    order_purchase_timestamp: datetime
    
    class Config:
        # Giúp Pydantic tự động đọc dữ liệu từ SQLAlchemy Model Object
        from_attributes = True