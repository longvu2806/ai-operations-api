from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

# Khởi tạo Engine với Connection Pooling
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=10,        # Giữ sẵn 10 kết nối trong pool để query nhanh
    max_overflow=20,     # Mở rộng thêm tối đa 20 kết nối nếu có nhiều request cùng lúc
    pool_recycle=3600    # Reset kết nối sau 1 giờ để tránh lỗi "MySQL server has gone away"
)

# Khởi tạo phiên làm việc (Session)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class để các file Models (geo.py, order.py...) kế thừa
Base = declarative_base()

# Dependency: Hàm này sẽ cung cấp session DB cho các API Endpoints và tự động đóng lại
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()