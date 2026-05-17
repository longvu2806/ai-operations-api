from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import get_db
from schemas.chat import ChatRequest, ChatResponse
from crud.chat import execute_raw_sql

router = APIRouter()

@router.post("/", response_model=ChatResponse)
def chat_with_database(request: ChatRequest, db: Session = Depends(get_db)):
    user_message = request.message
    
    # 1. CHẠY LANGCHAIN (Giả lập)
    # Lộ trình tiếp theo: Đưa user_message vào LLM Agent để nó nhả ra câu SQL.
    # Tạm thời gán cứng 1 câu SQL để test luồng:
    mock_generated_sql = "SELECT order_status, COUNT(*) as total FROM olist_orders GROUP BY order_status"
    
    try:
        # 2. Thực thi SQL thực tế dưới DB
        query_result = execute_raw_sql(db, mock_generated_sql)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Lỗi truy vấn SQL: {str(e)}")

    # 3. Trả về Frontend
    return ChatResponse(
        sql_query=mock_generated_sql,
        data=query_result,
        message="Dưới đây là thống kê trạng thái đơn hàng (Dữ liệu test)."
    )