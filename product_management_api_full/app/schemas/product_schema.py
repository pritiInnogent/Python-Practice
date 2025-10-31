from pydantic import BaseModel,ConfigDict, Field, condecimal
from typing import Optional
from app.schemas.company_schema import CompanyRead
from app.schemas.category_schema import CategoryRead

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    price: float = Field(..., ge=0)
    description: Optional[str] = Field(None, max_length=1000)
    company_id: int
    category_id: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    price: Optional[float] = Field(None, ge=0)
    description: Optional[str] = Field(None, max_length=1000)
    company_id: Optional[int]
    category_id: Optional[int]

class ProductRead(ProductBase):
    id: int
    company: Optional[CompanyRead]
    category: Optional[CategoryRead]
    class ConfigDict:
        # orm_mode = True
        from_attributes = True
