from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.category import Category
from app.schemas.category_schema import CategoryCreate, CategoryUpdate

def create_category(db: Session, category_in: CategoryCreate) -> Category:
    existing = db.query(Category).filter(Category.name == category_in.name).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Category with this name already exists')
    db_obj = Category(**category_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_category(db: Session, category_id: int):
    return db.query(Category).filter(Category.id == category_id).first()

def get_categories(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Category).offset(skip).limit(limit).all()

def update_category(db: Session, category_id: int, category_in: CategoryUpdate):
    db_obj = get_category(db, category_id)
    if not db_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Category not found')
    if category_in.name:
        exists = db.query(Category).filter(Category.name == category_in.name, Category.id != category_id).first()
        if exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Another category with this name exists')
        db_obj.name = category_in.name
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_category(db: Session, category_id: int):
    db_obj = get_category(db, category_id)
    if not db_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Category not found')
    db.delete(db_obj)
    db.commit()
    return True

def search_categories(db: Session, q: str = None, skip: int = 0, limit: int = 50):
    query = db.query(Category)
    if q:
        q_like = f"%{q}%"
        query = query.filter(Category.name.ilike(q_like))
    return query.offset(skip).limit(limit).all()
