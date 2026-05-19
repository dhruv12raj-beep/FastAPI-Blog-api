from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from app.services import auth_service
from sqlalchemy.orm import Session
from app import schemas
from app.database import get_db


router = APIRouter(prefix= "/Auth", tags= ["Authentication"])


@router.post("/users", status_code= status.HTTP_200_OK, response_model=schemas.UserResponse)
def create_user(request: schemas.UserCreate, db: Session = Depends(get_db)):
    return auth_service.create_user(request = request , db = db )


@router.post("/login", status_code= status.HTTP_200_OK)
def login(user_credentials: OAuth2PasswordRequestForm= Depends(), db: Session=Depends(get_db)):
    return auth_service.login(user_credentials=user_credentials, db=db)