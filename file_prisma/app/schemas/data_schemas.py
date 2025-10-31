from pydantic import BaseModel, EmailStr, conint, constr

class RecordCreate(BaseModel):
    name: constr(strip_whitespace=True, min_length=2)
    email: EmailStr
    age: conint(gt=0, lt=120)
