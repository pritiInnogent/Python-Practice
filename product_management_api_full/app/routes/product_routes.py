from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.deps import get_db
from app.schemas.product_schema import ProductCreate, ProductRead, ProductUpdate
from app.crud import product_crud
from app.core.logging_config import logger

router = APIRouter(prefix='/products', tags=['Products'])

@router.post('/', response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    logger.info('Create product: %s', product.name)
    return product_crud.create_product(db, product)

@router.get('/', response_model=List[ProductRead])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return product_crud.get_products(db, skip, limit)


@router.get('/search', response_model=List[ProductRead])
def search_products(
    q: Optional[str] = Query(None),
    company_id: Optional[int] = Query(None),
    category_id: Optional[int] = Query(None),
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    return product_crud.search_products(db, q, company_id, category_id, skip, limit)


@router.get('/{product_id}', response_model=ProductRead)
def get_product(product_id: int, db: Session = Depends(get_db)):
    db_obj = product_crud.get_product(db, product_id)
    if not db_obj:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail='Product not found')
    return db_obj

@router.put('/{product_id}', response_model=ProductRead)
def update_product(product_id: int, product: ProductUpdate, db: Session = Depends(get_db)):
    return product_crud.update_product(db, product_id, product)

@router.delete('/{product_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_crud.delete_product(db, product_id)
    return

# @router.get('/search', response_model=List[ProductRead])
# def search_products(
#     q: Optional[str] = Query(None),
#     company_id: Optional[int] = Query(None),
#     category_id: Optional[int] = Query(None),
#     skip: int = 0,
#     limit: int = 50,
#     db: Session = Depends(get_db)
# ):
#     return product_crud.search_products(db, q, company_id, category_id, skip, limit)
