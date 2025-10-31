from fastapi import APIRouter, HTTPException
from app.schemas.category_schemas import CategoryCreate, CategoryRead
from app.prisma.client import prisma

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryRead)
async def create_category(data: CategoryCreate):
    return await prisma.category.create(data=data.dict())

@router.get("/", response_model=list[CategoryRead])
async def get_categories():
    return await prisma.category.find_many()

@router.get("/{category_id}", response_model=CategoryRead)
async def get_category(category_id: int):
    category = await prisma.category.find_unique(where={"id": category_id})
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.put("/{category_id}", response_model=CategoryRead)
async def update_category(category_id: int, data: CategoryCreate):
    return await prisma.category.update(where={"id": category_id}, data=data.dict())

@router.delete("/{category_id}")
async def delete_category(category_id: int):
    await prisma.category.delete(where={"id": category_id})
    return {"message": "Category deleted successfully"}
