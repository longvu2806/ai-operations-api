from fastapi import FastAPI
from api.router import api_router
from core.database import engine
from models import geo, order, user # Cần import để Base nhận diện được các bảng

# Lệnh này sẽ tự động kiểm tra, nếu bảng chưa có trong MySQL thì nó tự tạo!
# (Vì bạn đã có sẵn ở Workbench nên nó sẽ bỏ qua, rất an toàn).
geo.Base.metadata.create_all(bind=engine)
user.Base.metadata.create_all(bind=engine)
order.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Powered Operations API",
    description="Backend API hỗ trợ truy vấn SQL tự nhiên và dự báo giao hàng.",
    version="1.0.0"
)

# Gắn toàn bộ quầy lễ tân vào App
app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Server đang chạy! Hãy truy cập /docs để xem tài liệu API."}