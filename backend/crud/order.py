from sqlalchemy.orm import Session
from models.order import Order, OrderItem, Product
from models.user import  Customer, Seller
import uuid
from datetime import datetime, timedelta

# --- HÀM 1: Lấy feature sản phẩm cho XGBoost ---
def get_product_weight(db: Session, product_id: str):
    product = db.query(Product).filter(Product.product_id == product_id).first()
    return product.product_weight_g if product else 0.0

# --- HÀM 2: Ghi dữ liệu vào DB (Sử dụng Transaction) ---
def create_predicted_order(db: Session, customer_id: str, seller_id: str, product_id: str, estimated_days: float):
    try:
        # Sinh ID mới cho đơn hàng
        new_order_id = str(uuid.uuid4())
        current_time = datetime.now()
        estimated_date = current_time + timedelta(days=estimated_days)
        
        # 1. Tạo bản ghi Đơn hàng chính
        new_order = Order(
            order_id=new_order_id,
            customer_id=customer_id,
            order_status="created",
            order_purchase_timestamp=current_time,
            order_estimated_delivery_date=estimated_date
        )
        db.add(new_order)
        
        # 2. Tạo bản ghi Chi tiết đơn hàng (Item)
        new_item = OrderItem(
            order_id=new_order_id,
            order_item_id=1,
            product_id=product_id,
            seller_id=seller_id,
            price=0.0, # (Thực tế sẽ lấy giá từ DB, tạm set 0)
            freight_value=0.0
        )
        db.add(new_item)
        
        # 3. Chốt giao dịch (Lưu cả 2 bảng cùng lúc)
        db.commit()
        # Refresh để lấy data mới nhất từ DB lên object
        db.refresh(new_order) 
        
        return new_order
        
    except Exception as e:
        # Nếu có lỗi (vd: sai khóa ngoại customer_id), HỦY BỎ toàn bộ, không ghi nửa vời
        db.rollback() 
        raise e