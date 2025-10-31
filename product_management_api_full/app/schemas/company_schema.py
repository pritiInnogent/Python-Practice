from pydantic import BaseModel, Field  , ConfigDict
from typing import Optional

class CompanyBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    description: Optional[str] = Field(None, max_length=255)

class CompanyCreate(CompanyBase):
    pass

class CompanyUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=150)
    description: Optional[str] = Field(None, max_length=255)

class CompanyRead(CompanyBase):
    id: int
    class ConfigDict:
        # orm_mode = True
        from_attributes = True
