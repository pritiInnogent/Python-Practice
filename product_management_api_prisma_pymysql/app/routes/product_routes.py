from fastapi import APIRouter, HTTPException, Query
from app.schemas.product_schemas import ProductCreate, ProductRead
from app.prisma.client import prisma

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductRead)
async def create_product(data: ProductCreate):
    return await prisma.product.create(data=data.dict())

@router.get("/", response_model=list[ProductRead])
async def get_products():
    return await prisma.product.find_many()

@router.get("/search", response_model=list[ProductRead])
async def search_products(
    name: str | None = Query(None),
    company_id: int | None = Query(None),
    category_id: int | None = Query(None)
):
    filters = {}
    if name:
        filters["name"] = {"contains": name}
    if company_id:
        filters["company_id"] = company_id
    if category_id:
        filters["category_id"] = category_id

    return await prisma.product.find_many(where=filters)

@router.get("/{product_id}", response_model=ProductRead)
async def get_product(product_id: int):
    product = await prisma.product.find_unique(where={"id": product_id})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=ProductRead)
async def update_product(product_id: int, data: ProductCreate):
    return await prisma.product.update(where={"id": product_id}, data=data.dict())

@router.delete("/{product_id}")
async def delete_product(product_id: int):
    await prisma.product.delete(where={"id": product_id})
    return {"message": "Product deleted successfully"}
