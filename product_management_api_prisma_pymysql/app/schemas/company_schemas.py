from pydantic import BaseModel

class CompanyBase(BaseModel):
    name: str
    description: str | None = None

class CompanyCreate(CompanyBase):
    pass

class CompanyRead(CompanyBase):
    id: int
    class Config:
        orm_mode = True
