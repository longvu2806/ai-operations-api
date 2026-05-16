from sqlalchemy.orm import Session
from sqlalchemy import func
from models.geo import Geolocation

def get_coordinates_by_zip(db: Session, zip_code: str):
    """
    Truy xuất tọa độ (Lat, Lng) dựa trên mã bưu điện.
    Lưu ý: 1 zip_code trong Olist có thể có nhiều tọa độ, ta dùng hàm func.avg để lấy trung bình.
    """
    result = db.query(
        func.avg(Geolocation.geolocation_lat).label('lat'),
        func.avg(Geolocation.geolocation_lng).label('lng')
    ).filter(
        Geolocation.geolocation_zip_code_prefix == zip_code
    ).first()
    
    # Trả về tuple (lat, lng) hoặc None nếu không tìm thấy
    if result and result.lat is not None and result.lng is not None:
        return (result.lat, result.lng)
    return None