from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.deps import get_db
from app.schemas.category_schema import CategoryCreate, CategoryRead, CategoryUpdate
from app.crud import category_crud
from app.core.logging_config import logger

router = APIRouter(prefix='/categories', tags=['Categories'])

@router.post('/', response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    logger.info('Create category request: %s', category.name)
    return category_crud.create_category(db, category)

@router.get('/search', response_model=List[CategoryRead])
def search_categories(q: Optional[str] = None, skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return category_crud.search_categories(db, q, skip, limit)


@router.get('/', response_model=List[CategoryRead])
def list_categories(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return category_crud.get_categories(db, skip, limit)

@router.get('/{category_id}', response_model=CategoryRead)
def get_category(category_id: int, db: Session = Depends(get_db)):
    db_obj = category_crud.get_category(db, category_id)
    if not db_obj:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail='Category not found')
    return db_obj

@router.put('/{category_id}', response_model=CategoryRead)
def update_category(category_id: int, category: CategoryUpdate, db: Session = Depends(get_db)):
    return category_crud.update_category(db, category_id, category)

@router.delete('/{category_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    category_crud.delete_category(db, category_id)
    return

