from jose import JWTError, jwt
from datetime import datetime,timedelta
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from app.config import settings


SECRET_KEY = settings.SECRET_KEY
ALOGORITHM= settings.ALOGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES= settings.ACCESS_TOKEN_EXPIRE_MINUTES

oauth_scheme = OAuth2PasswordBearer(tokenUrl="Auth/login")



def create_access_token(data:dict):
    to_encode = data.copy()

    expire= datetime.utcnow() +timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})

    encoded_jwt= jwt.encode(to_encode,SECRET_KEY,algorithm=ALOGORITHM)

    return encoded_jwt


def verify_access_token(token:str):
    credentials_exeception= HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate Credentials")
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=ALOGORITHM)
        
        user_id = payload.get("user_id")

        if user_id is None:
            raise credentials_exeception
        
        return user_id
    
    except JWTError:
        raise credentials_exeception
    
def get_current_user(token: str = Depends(oauth_scheme),db:Session=Depends(get_db)):
    user_id = verify_access_token(token)
    user = db.query(models.User).filter(models.User.id == user_id).first()
    return user
