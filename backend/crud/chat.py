from sqlalchemy.orm import Session
from sqlalchemy import text

def execute_raw_sql(db: Session, sql_query: str):
    """
    Thực thi câu SQL thuần được sinh ra từ LangChain/LLM.
    """
    # Khuyến nghị: Trong thực tế cần có hàm check xem sql_query có chứa DROP/DELETE không trước khi chạy
    result = db.execute(text(sql_query))
    
    # Lấy tên các cột (Headers)
    keys = result.keys()
    
    # Đóng gói dữ liệu thành mảng dictionary (dạng JSON-friendly)
    data = [dict(zip(keys, row)) for row in result.fetchall()]
    return data