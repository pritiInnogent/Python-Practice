from pydantic import BaseModel, Field , ConfigDict
from typing import Optional

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=150)

class CategoryRead(CategoryBase):
    id: int
    class ConfigDict:
        # orm_mode = True
        from_attributes = True

