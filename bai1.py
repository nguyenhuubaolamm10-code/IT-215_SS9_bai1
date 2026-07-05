from typing import Literal 
from pydantic import BaseModel, Field, field_validator
  
class TaskCreateSchema(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=1)
    assignee: str = Field(..., min_length=1)
    priority: int = Field(..., ge=1, le=5)
 
    @field_validator("title", "description")
    @classmethod
    def field_not_blank(cls, value: str) -> str:
        if value.strip() == "":
            raise ValueError("Trường dữ liệu không được là chuỗi rỗng hoặc chỉ chứa khoảng trắng.")
        return value
 
    @field_validator("assignee")
    @classmethod
    def assignee_no_extra_whitespace(cls, value: str) -> str:
        stripped = value.strip()
        if stripped == "" or stripped != value:
            raise ValueError(
                "assignee không được để trống và không được chứa khoảng trắng thừa ở đầu/cuối."
            )
        return stripped
  
class TaskStatusUpdateSchema(BaseModel):
    status: Literal["todo", "in_progress", "done"] = Field(...)
 
class TaskResponseSchema(BaseModel):
    id: int
    title: str
    description: str
    assignee: str
    priority: int
    status: str
    created_at: str
  
class UnifiedEnvelopeSchema(BaseModel):
    statusCode: int
    message: str
    data: object | None = None
    error: str | None = None
    timestamp: str
    path: str
 