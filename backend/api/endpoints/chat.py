import re
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from core.database import get_db
from core.config import settings
from schemas.chat import ChatRequest, ChatResponse
from crud.chat import execute_raw_sql

router = APIRouter()

# Dạy cho AI biết cấu trúc Database của bạn (Tùy chỉnh thêm bảng nếu cần)
SCHEMA_CONTEXT = """
Bạn là một Data Analyst cấp cao, chuyên gia về MySQL. Nhiệm vụ của bạn là chuyển đổi câu hỏi ngôn ngữ tự nhiên của người dùng thành câu lệnh SQL tối ưu.

Dưới đây là cấu trúc Database Thương mại điện tử (đã chuẩn hóa BCNF). Chú ý kỹ các Khóa chính (PK) và Khóa ngoại (FK) để thực hiện lệnh JOIN chính xác:

### 1. KHỐI THÔNG TIN ĐỊA LÝ (Geo-Chain)
- `states` (state_code PK)
- `cities` (city_id PK, state_code FK -> states.state_code, city_name)
- `locations` (zip_code_prefix PK, city_id FK -> cities.city_id)
- `olist_geolocation` (id PK, geolocation_zip_code_prefix FK -> locations.zip_code_prefix, geolocation_lat, geolocation_lng)

### 2. KHỐI TÁC NHÂN (Actors)
- `olist_customers` (customer_id PK, customer_unique_id, customer_zip_code_prefix FK -> locations.zip_code_prefix)
- `olist_sellers` (seller_id PK, seller_zip_code_prefix FK -> locations.zip_code_prefix)

### 3. KHỐI ĐƠN HÀNG VÀ GIAO DỊCH (Core Fact Tables)
- `olist_orders` (order_id PK, customer_id FK -> olist_customers.customer_id, order_status, order_purchase_timestamp, order_approved_at, order_delivered_carrier_date, order_delivered_customer_date, order_estimated_delivery_date)
- `olist_order_items` (order_id PK/FK -> olist_orders.order_id, order_item_id PK, product_id FK -> olist_products.product_id, seller_id FK -> olist_sellers.seller_id, shipping_limit_date, price, freight_value)
- `olist_order_payments` (order_id PK/FK -> olist_orders.order_id, payment_sequential PK, payment_type, payment_installments, payment_value)
- `olist_order_reviews` (id PK, review_id, order_id FK -> olist_orders.order_id, review_score, review_comment_title, review_comment_message, review_creation_date, review_answer_timestamp)

### 4. KHỐI SẢN PHẨM & KHUYẾN MÃI
- `olist_products` (product_id PK, product_category_name FK -> product_category_name_translation.product_category_name, product_weight_g, product_length_cm, product_height_cm, product_width_cm, product_photos_qty, product_name_lenght, product_description_lenght)
- `product_category_name_translation` (product_category_name PK, product_category_name_english)
- `promotions` (promotion_id PK, promotion_name, discount_type, discount_value, start_date, end_date)
- `order_promotions` (order_id PK/FK -> olist_orders.order_id, promotion_id PK/FK -> promotions.promotion_id, applied_at)


### HƯỚNG DẪN JOIN ĐẶC BIỆT (BẮT BUỘC TUÂN THỦ):
1. Chuỗi địa lý (Geo-Chain): Để tìm tên Bang (state_code) hoặc tên Thành phố (city_name) của một Khách hàng/Người bán, BẮT BUỘC phải JOIN theo chuỗi: `olist_customers` (hoặc `olist_sellers`) -> `locations` -> `cities` -> `states`.
2. Doanh thu: Tính tổng doanh thu dựa trên cột `price` trong bảng `olist_order_items` hoặc `payment_value` trong bảng `olist_order_payments`.
3. Dịch thuật: Nếu người dùng hỏi tên danh mục sản phẩm bằng tiếng Anh, hãy JOIN với bảng `product_category_name_translation` để lấy cột `product_category_name_english`.

### QUY TẮC AN TOÀN VÀ ĐẦU RA:
- Trả về DUY NHẤT câu lệnh SQL, KHÔNG giải thích, KHÔNG dùng markdown định dạng code (như ```sql).
- Lệnh SQL luôn dùng SELECT, TUYỆT ĐỐI KHÔNG dùng DROP, DELETE, UPDATE, ALTER, TRUNCATE.
- Luôn thêm LIMIT 50 ở cuối câu truy vấn nếu không có hàm tập hợp (như SUM, COUNT) để tránh quá tải CSDL.
"""
@router.post("/", response_model=ChatResponse)
def chat_with_database(request: ChatRequest, db: Session = Depends(get_db)):
    user_message = request.message
    
    try:
        # 1. GỌI LLM: Kết nối với máy chủ AI của Google
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            api_key=settings.GOOGLE_API_KEY,
            temperature=0 # Độ sáng tạo = 0 để bắt nó viết code SQL chính xác tuyệt đối
        )
        
        # 2. Tạo kịch bản ghép Context DB và Câu hỏi của người dùng
        prompt_template = PromptTemplate.from_template(
            "{schema_context}\n\nCâu hỏi của User: {question}\nSQL Query:"
        )
        prompt = prompt_template.format(schema_context=SCHEMA_CONTEXT, question=user_message)
        
        # 3. GỌI API THỰC TẾ (Đây chính là khoảnh khắc Backend nói chuyện với AI)
        ai_response = llm.invoke(prompt)
        raw_sql = ai_response.content.strip()
        
        # 4. Dọn dẹp rác (đề phòng AI lỡ trả về markdown ```sql )
        clean_sql = re.sub(r"```sql|```", "", raw_sql).strip()
        
        # 5. Đưa câu SQL vừa dịch được xuống MySQL chạy thật
        query_result = execute_raw_sql(db, clean_sql)
        
        # 6. Trả kết quả về
        return ChatResponse(
            sql_query=clean_sql,
            data=query_result,
            message="Truy vấn thành công thông qua Gemini AI!"
        )
        
    except Exception as e:
        # Nếu AI dịch sai SQL, MySQL sẽ ném lỗi ở đây
        raise HTTPException(status_code=400, detail=f"Lỗi AI hoặc truy vấn SQL: {str(e)}")