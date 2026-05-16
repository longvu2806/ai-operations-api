from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base

class Customer(Base):
    __tablename__ = "olist_customers"
    
    customer_id = Column(String(50), primary_key=True, index=True)
    customer_unique_id = Column(String(50), nullable=True)
    customer_zip_code_prefix = Column(String(50), ForeignKey("locations.zip_code_prefix"), nullable=False)
    
    # Trỏ ngược về class Location trong geo.py
    location = relationship("Location", back_populates="customers")
    # 1 Customer có nhiều Orders
    orders = relationship("Order", back_populates="customer")

class Seller(Base):
    __tablename__ = "olist_sellers"
    
    seller_id = Column(String(50), primary_key=True, index=True)
    seller_zip_code_prefix = Column(String(50), ForeignKey("locations.zip_code_prefix"), nullable=False)
    
    # Trỏ ngược về class Location trong geo.py
    location = relationship("Location", back_populates="sellers")
    # 1 Seller có nhiều Order Items
    order_items = relationship("OrderItem", back_populates="seller")