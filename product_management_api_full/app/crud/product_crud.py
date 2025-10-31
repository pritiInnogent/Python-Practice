from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from sqlalchemy import or_, and_
from app.models.product import Product
from app.models.company import Company
from app.models.category import Category
from app.schemas.product_schema import ProductCreate, ProductUpdate

def create_product(db: Session, product_in: ProductCreate) -> Product:
    # validate foreign keys
    comp = db.query(Company).filter(Company.id == product_in.company_id).first()
    if not comp:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Company not found')
    cat = db.query(Category).filter(Category.id == product_in.category_id).first()
    if not cat:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Category not found')

    # prevent duplicate by name + company
    existing = db.query(Product).filter(Product.name == product_in.name, Product.company_id == product_in.company_id).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Product with same name already exists for this company')

    db_obj = Product(**product_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_product(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()

def get_products(db: Session, skip: int = 0, limit: int = 50):
    return db.query(Product).offset(skip).limit(limit).all()

def update_product(db: Session, product_id: int, product_in: ProductUpdate):
    db_obj = get_product(db, product_id)
    if not db_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Product not found')

    if product_in.company_id is not None:
        comp = db.query(Company).filter(Company.id == product_in.company_id).first()
        if not comp:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Company not found')
        db_obj.company_id = product_in.company_id
    if product_in.category_id is not None:
        cat = db.query(Category).filter(Category.id == product_in.category_id).first()
        if not cat:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Category not found')
        db_obj.category_id = product_in.category_id
    if product_in.name is not None:
        # check duplicate within company
        exists = db.query(Product).filter(Product.name == product_in.name, Product.company_id == db_obj.company_id, Product.id != product_id).first()
        if exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Another product with this name exists for the same company')
        db_obj.name = product_in.name
    if product_in.price is not None:
        db_obj.price = product_in.price
    if product_in.description is not None:
        db_obj.description = product_in.description

    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_product(db: Session, product_id: int):
    db_obj = get_product(db, product_id)
    if not db_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Product not found')
    db.delete(db_obj)
    db.commit()
    return True

def search_products(db: Session, q: str = None, company_id: int = None, category_id: int = None, skip: int = 0, limit: int = 50):
    query = db.query(Product)
    if q:
        q_like = f"%{q}%"
        query = query.filter(or_(Product.name.ilike(q_like), Product.description.ilike(q_like)))
    if company_id:
        query = query.filter(Product.company_id == company_id)
    if category_id:
        query = query.filter(Product.category_id == category_id)
    return query.offset(skip).limit(limit).all()
