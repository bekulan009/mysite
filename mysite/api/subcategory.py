from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import SubCategory
from mysite.database.schema import SubcategoryInputSchema, SubcategoryOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

subcategory_router = APIRouter(prefix='/subcategory', tags=['SubCategory CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@subcategory_router.post('/', response_model = SubcategoryOutSchema)
async def create_subcategory(subcategory: SubcategoryInputSchema, db: Session= Depends(get_db)):
  subcategory_db = SubCategory(**subcategory.dict())
  db.add(subcategory_db)
  db.commit()
  db.refresh(subcategory_db)
  return subcategory_db

@subcategory_router.get('/', response_model=List[SubcategoryOutSchema])
async def list_category(db: Session= Depends(get_db)):
    return db.query(SubCategory).all()

@subcategory_router.get('/{subcategory_id}', response_model=SubcategoryOutSchema)
async def detail_subcategory(subcategory_id: int, db: Session= Depends(get_db)):
   subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
   if not subcategory_db:
       raise HTTPException (detail='Мыныдай маалымат жок', status_code=400)
   return subcategory_db


@subcategory_router.put('/{subcategory_id}', response_model= dict)
async def update_subcategory(subcategory_id:int,subcategory:SubcategoryInputSchema,
                          db:Session= Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id==subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='ТАКОЙ КАТЕГОРИИ НЕТ', status_code=400)

    for subcategory_key, subcategory_value in subcategory.dict().items():
         setattr(subcategory_db,subcategory_key,subcategory_value)

    db.commit()
    db.refresh(subcategory_db)
    return {'message': 'КАТЕГОРИЯ ИЗМЕНИЛОСЬ'}


@subcategory_router.delete('/{subcategory_id}', response_model=dict)
async def delete_subcategory(subcategory_id: int, db: Session = Depends(get_db)):
    subcategory_db = db.query(SubCategory).filter(SubCategory.id == subcategory_id).first()
    if not subcategory_db:
        raise HTTPException(detail='ТАКОЙ SubCategory НЕТ', status_code=400)

    db.delete(subcategory_db)
    db.commit()
    return {'message': 'subcategory delete'}