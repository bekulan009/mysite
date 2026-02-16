from fastapi import APIRouter, HTTPException, Depends
from unicodedata import category

from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageInputSchema, ProductImageOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

profuct_image_router = APIRouter(prefix='/profuct_image', tags=['ProductImage CRUD'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@profuct_image_router.post('/', response_model =ProductImageOutSchema)
async def create_profuct_image(profuct_image: ProductImageInputSchema, db: Session= Depends(get_db)):
  profuct_image_db = ProductImage(**profuct_image.dict())
  db.add(profuct_image_db)
  db.commit()
  db.refresh(profuct_image_db)
  return profuct_image_db

@profuct_image_router.get('/', response_model=List[ProductImageOutSchema])
async def list_user( db: Session= Depends(get_db)):
    return db.query(ProductImage).all()

@profuct_image_router.get('/{profuct_image_id}', response_model=ProductImageOutSchema)
async def detail_user(user_id: int, db: Session= Depends(get_db)):
   profuct_image_db = db.query(ProductImage).filter(ProductImage.id==user_id).first()
   if not profuct_image_db:
       raise HTTPException (detail='Мыныдай маалымат жок', status_code=400)
   return profuct_image_db


@profuct_image_router.put('/{profuct_image_id}', response_model= dict)
async def update_profuct_image(profuct_image_id:int,profuct_image:ProductImageInputSchema,
                          db:Session= Depends(get_db)):
    profuct_image_db = db.query(ProductImage).filter(ProductImage.id==profuct_image_id).first()
    if not profuct_image_db:
        raise HTTPException(detail='ТАКОЙ ProductImage НЕТ', status_code=400)

    for profuct_image_key, profuct_image_value in profuct_image.dict().items():
         setattr(profuct_image_db,profuct_image_key,profuct_image_value)

    db.commit()
    db.refresh(profuct_image_db)
    return {'message': 'ProductImage ИЗМЕНИЛОСЬ'}


@profuct_image_router.delete('/{profuct_image_id}', response_model=dict)
async def delete_profuct_image(profuct_image_id: int, db: Session = Depends(get_db)):
    profuct_image_db = db.query(ProductImage).filter(ProductImage.id == profuct_image_id).first()
    if not profuct_image_db:
        raise HTTPException(detail='ТАКОЙ ProductImage НЕТ', status_code=400)

    db.delete(profuct_image_db)
    db.commit()
    return {'message': 'ProductImage delete'}