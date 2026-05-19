from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.oauth2 import get_current_user
from app.services import blog_service

router = APIRouter(prefix="/blogs",tags= ["Blogs"])

@router.post("/",status_code=status.HTTP_201_CREATED, response_model=schemas.BlogResponse)
def create_blog(blog :schemas.BlogCreate,db :Session=Depends(get_db),current_user : models.User=Depends(get_current_user)):
    return blog_service.create_blog(blog = blog, db=db, current_user=current_user)


@router.get("/",status_code=status.HTTP_200_OK, response_model=list[schemas.BlogResponse])
def get_blogs(db:Session = Depends(get_db), limit :int =5 , skip : int = 0, search: str =""):
    return blog_service.get_blogs(db=db, limit=limit , skip =skip , search = search)


@router.get("/{id}",status_code=status.HTTP_302_FOUND, response_model=schemas.BlogResponse)
def get_blog(id :int , db :Session=Depends(get_db)):
    return blog_service.get_blog(id=id, db= db)


@router.put("/{id}",status_code = status.HTTP_202_ACCEPTED, response_model= schemas.BlogResponse)
def update_blog(id:int, updated_blog : schemas.BlogCreate , db: Session= Depends(get_db),current_user : models.User = Depends(get_current_user)):
    return blog_service.update_blog(id = id , updated_blog = updated_blog, db= db , current_user=current_user)


@router.delete("/{id}", status_code = status.HTTP_200_OK)
def delete_blog(id:int, db :Session= Depends(get_db), current_user:models.User=Depends(get_current_user)):
   return blog_service.delete_blog(id = id , db= db, current_user=current_user)

