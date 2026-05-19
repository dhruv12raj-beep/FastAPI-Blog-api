from app import schemas , models 
from sqlalchemy.orm import Session
from fastapi import Depends , HTTPException, status
from app.utils import hash_password , verify_password
from app.database import get_db
from fastapi.security import OAuth2PasswordRequestForm
from app.oauth2 import create_access_token


def create_user(request: schemas.UserCreate, db: Session = Depends(get_db)):
    hashed_password = hash_password(request.password)
    request.password = hashed_password

    new_user = models.User(email= request.email, password= request.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def login(user_credentials: OAuth2PasswordRequestForm= Depends(), db: Session=Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == user_credentials.username).first()

    if not user:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")
    
    if not verify_password(user_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials")
    
    access_token = create_access_token(data = {"user_id": user.id})

    return {"access_token" : access_token,
            "token_type": "bearer"}