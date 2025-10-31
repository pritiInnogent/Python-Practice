from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional
from app.deps import get_db
from app.schemas.company_schema import CompanyCreate, CompanyRead, CompanyUpdate
from app.crud import company_crud
from app.core.logging_config import logger

router = APIRouter(prefix='/companies', tags=['Companies'])

@router.post('/', response_model=CompanyRead, status_code=status.HTTP_201_CREATED)
def create_company(company: CompanyCreate, db: Session = Depends(get_db)):
    logger.info('Create company request: %s', company.name)
    return company_crud.create_company(db, company)

@router.get('/search', response_model=List[CompanyRead])
def search_companies(q: Optional[str] = None, skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return company_crud.search_companies(db, q, skip, limit)

@router.get('/', response_model=List[CompanyRead])
def list_companies(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return company_crud.get_companies(db, skip, limit)

@router.get('/{company_id}', response_model=CompanyRead)
def get_company(company_id: int, db: Session = Depends(get_db)):
    db_obj = company_crud.get_company(db, company_id)
    if not db_obj:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail='Company not found')
    return db_obj

@router.put('/{company_id}', response_model=CompanyRead)
def update_company(company_id: int, company: CompanyUpdate, db: Session = Depends(get_db)):
    return company_crud.update_company(db, company_id, company)

@router.delete('/{company_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_company(company_id: int, db: Session = Depends(get_db)):
    company_crud.delete_company(db, company_id)
    return


