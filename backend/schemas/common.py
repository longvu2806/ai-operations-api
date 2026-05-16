from pydantic import BaseModel
from typing import Any, Optional

class ErrorResponse(BaseModel):
    status: str = "error"
    error_code: int
    detail: str

class SuccessResponse(BaseModel):
    status: str = "success"
    message: str
    data: Optional[Any] = None