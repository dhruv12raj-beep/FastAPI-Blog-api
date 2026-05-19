from pydantic import BaseModel, EmailStr , Field
from datetime import datetime
class UserOut(BaseModel):
    id :int
    email : EmailStr

    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    email: EmailStr
    password : str = Field(min_length=6, max_length=20)


class UserResponse(BaseModel):
    id : int
    email : EmailStr

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email : EmailStr
    password  : str = Field(min_length=6, max_length=20)


class BlogCreate(BaseModel):
    title:str = Field(min_length=3, max_length=100)
    content:str = Field(min_lenght=10)

class BlogResponse(BaseModel):
    id:int
    title:str
    content: str
    owner : UserOut
    created_at : datetime
    class Config:
        from_attributes = True



