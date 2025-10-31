from fastapi import APIRouter, HTTPException
from app.schemas.company_schemas import CompanyCreate, CompanyRead
from app.prisma.client import prisma

router = APIRouter(prefix="/companies", tags=["Companies"])

@router.post("/", response_model=CompanyRead)
async def create_company(data: CompanyCreate):
    company = await prisma.company.create(data=data.dict())
    return company

@router.get("/", response_model=list[CompanyRead])
async def get_companies():
    return await prisma.company.find_many()

@router.get("/{company_id}", response_model=CompanyRead)
async def get_company(company_id: int):
    company = await prisma.company.find_unique(where={"id": company_id})
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company

@router.put("/{company_id}", response_model=CompanyRead)
async def update_company(company_id: int, data: CompanyCreate):
    company = await prisma.company.update(where={"id": company_id}, data=data.dict())
    return company

@router.delete("/{company_id}")
async def delete_company(company_id: int):
    await prisma.company.delete(where={"id": company_id})
    return {"message": "Company deleted successfully"}
