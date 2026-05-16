from sqlalchemy import Column, String, Integer, Double, ForeignKey
from sqlalchemy.orm import relationship
from core.database import Base

class State(Base):
    __tablename__ = "states"
    
    state_code = Column(String(10), primary_key=True, index=True)
    
    # 1 State có nhiều Cities
    cities = relationship("City", back_populates="state")

class City(Base):
    __tablename__ = "cities"
    
    city_id = Column(Integer, primary_key=True, index=True)
    state_code = Column(String(10), ForeignKey("states.state_code"), nullable=False)
    city_name = Column(String(100), nullable=False)
    
    state = relationship("State", back_populates="cities")
    # 1 City có nhiều Locations (Mã bưu điện)
    locations = relationship("Location", back_populates="city")

class Location(Base):
    __tablename__ = "locations"
    
    zip_code_prefix = Column(String(50), primary_key=True, index=True)
    city_id = Column(Integer, ForeignKey("cities.city_id"), nullable=False)
    
    city = relationship("City", back_populates="locations")
    
    # Liên kết 1-N tới Geolocation
    geolocations = relationship("Geolocation", back_populates="location")
    
    # Tham chiếu chéo sang file user.py bằng String Reference để tránh circular import
    customers = relationship("Customer", back_populates="location")
    sellers = relationship("Seller", back_populates="location")

class Geolocation(Base):
    __tablename__ = "olist_geolocation"
    
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    geolocation_zip_code_prefix = Column(String(50), ForeignKey("locations.zip_code_prefix"), nullable=False)
    geolocation_lat = Column(Double, nullable=False)
    geolocation_lng = Column(Double, nullable=False)
    
    location = relationship("Location", back_populates="geolocations")