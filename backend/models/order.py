from sqlalchemy import Column, String, Integer, Double, DateTime, ForeignKey, Text, BigInteger
from sqlalchemy.orm import relationship
from core.database import Base

# ==========================================
# KHỐI TRANSLATION & PRODUCT
# ==========================================
class ProductCategoryTranslation(Base):
    __tablename__ = "product_category_name_translation"
    
    product_category_name = Column(String(100), primary_key=True, index=True)
    product_category_name_english = Column(Text)
    
    # Liên kết 1-N với Product
    products = relationship("Product", back_populates="category_translation")

class Product(Base):
    __tablename__ = "olist_products"
    
    product_id = Column(String(50), primary_key=True, index=True)
    # Khóa ngoại trỏ sang bảng Translation
    product_category_name = Column(String(100), ForeignKey("product_category_name_translation.product_category_name"))
    
    product_weight_g = Column(Double)
    product_description_lenght = Column(Double)
    product_name_lenght = Column(Double)
    product_photos_qty = Column(Double)
    product_length_cm = Column(Double)
    product_height_cm = Column(Double)
    product_width_cm = Column(Double)
    
    order_items = relationship("OrderItem", back_populates="product")
    category_translation = relationship("ProductCategoryTranslation", back_populates="products")

# ==========================================
# KHỐI ORDER & RELATIONS (PAYMENT, REVIEW, ITEM)
# ==========================================
class Order(Base):
    __tablename__ = "olist_orders"
    
    order_id = Column(String(50), primary_key=True, index=True)
    customer_id = Column(String(50), ForeignKey("olist_customers.customer_id"), nullable=False)
    order_status = Column(String(20))
    order_purchase_timestamp = Column(DateTime)
    order_approved_at = Column(DateTime)
    order_delivered_carrier_date = Column(DateTime)
    order_delivered_customer_date = Column(DateTime)
    order_estimated_delivery_date = Column(DateTime)
    
    # Quan hệ với các bảng khác
    customer = relationship("Customer", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")
    order_promotions = relationship("OrderPromotion", back_populates="order")
    
    # KẾT NỐI MỚI: Tới Payment và Review
    payments = relationship("OrderPayment", back_populates="order")
    reviews = relationship("OrderReview", back_populates="order")

class OrderItem(Base):
    __tablename__ = "olist_order_items"
    
    order_id = Column(String(50), ForeignKey("olist_orders.order_id"), primary_key=True)
    order_item_id = Column(Integer, primary_key=True)
    
    product_id = Column(String(50), ForeignKey("olist_products.product_id"), nullable=False)
    seller_id = Column(String(50), ForeignKey("olist_sellers.seller_id"), nullable=False)
    shipping_limit_date = Column(String(50)) 
    price = Column(Double)
    freight_value = Column(Double)
    
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")
    seller = relationship("Seller", back_populates="order_items")

class OrderPayment(Base):
    __tablename__ = "olist_order_payments"
    
    # Khóa chính tổng hợp
    order_id = Column(String(50), ForeignKey("olist_orders.order_id"), primary_key=True)
    payment_sequential = Column(BigInteger, primary_key=True)
    
    payment_type = Column(Text)
    payment_installments = Column(BigInteger)
    payment_value = Column(Double)
    
    order = relationship("Order", back_populates="payments")

class OrderReview(Base):
    __tablename__ = "olist_order_reviews"
    
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    review_id = Column(Text)
    order_id = Column(String(50), ForeignKey("olist_orders.order_id"), nullable=False)
    
    review_score = Column(BigInteger)
    review_comment_title = Column(Text)
    review_comment_message = Column(Text)
    review_creation_date = Column(DateTime)
    review_answer_timestamp = Column(DateTime)
    
    order = relationship("Order", back_populates="reviews")

# ==========================================
# KHỐI PROMOTION
# ==========================================
class Promotion(Base):
    __tablename__ = "promotions"
    
    promotion_id = Column(String(50), primary_key=True, index=True)
    promotion_name = Column(String(100))
    discount_type = Column(String(20))
    discount_value = Column(Double)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    
    order_promotions = relationship("OrderPromotion", back_populates="promotion")

class OrderPromotion(Base):
    __tablename__ = "order_promotions"
    
    order_id = Column(String(50), ForeignKey("olist_orders.order_id"), primary_key=True)
    promotion_id = Column(String(50), ForeignKey("promotions.promotion_id"), primary_key=True)
    applied_at = Column(DateTime)
    
    order = relationship("Order", back_populates="order_promotions")
    promotion = relationship("Promotion", back_populates="order_promotions")