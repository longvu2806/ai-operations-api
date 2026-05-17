from fastapi import APIRouter
from api.endpoints import chat, predict

api_router = APIRouter()

# Dán nhãn (tags) để Swagger UI hiển thị đẹp mắt
api_router.include_router(chat.router, prefix="/chat", tags=["Feature A: NLP to SQL"])
api_router.include_router(predict.router, prefix="/predict", tags=["Feature B: AI Prediction"])