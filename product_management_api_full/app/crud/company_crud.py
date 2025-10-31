from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.company import Company
from app.schemas.company_schema import CompanyCreate, CompanyUpdate

def create_company(db: Session, company_in: CompanyCreate) -> Company:
    existing = db.query(Company).filter(Company.name == company_in.name).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Company with this name already exists')
    db_obj = Company(**company_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def get_company(db: Session, company_id: int):
    return db.query(Company).filter(Company.id == company_id).first()

def get_companies(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Company).offset(skip).limit(limit).all()

def update_company(db: Session, company_id: int, company_in: CompanyUpdate):
    db_obj = get_company(db, company_id)
    if not db_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Company not found')
    if company_in.name:
        exists = db.query(Company).filter(Company.name == company_in.name, Company.id != company_id).first()
        if exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Another company with this name exists')
        db_obj.name = company_in.name
    if company_in.description is not None:
        db_obj.description = company_in.description
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_company(db: Session, company_id: int):
    db_obj = get_company(db, company_id)
    if not db_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Company not found')
    db.delete(db_obj)
    db.commit()
    return True

def search_companies(db: Session, q: str = None, skip: int = 0, limit: int = 50):
    query = db.query(Company)
    if q:
        q_like = f"%{q}%"
        query = query.filter(Company.name.ilike(q_like) | Company.description.ilike(q_like))
    return query.offset(skip).limit(limit).all()
