from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

# --- REQUEST: Chiều từ Web gửi xuống ---
class ChatRequest(BaseModel):
    # Field giúp ta validation chặt chẽ hơn (không được rỗng, tối đa 500 ký tự)
    message: str = Field(..., min_length=2, max_length=500, description="Câu hỏi bằng ngôn ngữ tự nhiên của người dùng")
    session_id: Optional[str] = Field(None, description="ID phiên chat để lưu ngữ cảnh (nếu có)")

# --- RESPONSE: Chiều từ Backend trả lên ---
class ChatResponse(BaseModel):
    status: str = Field(default="success")
    sql_query: str = Field(..., description="Câu lệnh SQL đã được LLM sinh ra (để show ra cho hội đồng xem lúc thuyết trình)")
    # Dữ liệu trả về có thể là một mảng các dictionary (để Frontend render table)
    data: List[Dict[str, Any]] = Field(..., description="Kết quả truy vấn từ MySQL")
    message: str = Field(..., description="LLM giải thích ngắn gọn về kết quả")