from sqlalchemy import Column, Integer, String , ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True,index= True)
    email = Column(String, unique=True)
    password = Column(String)
    blogs = relationship("Blog", back_populates="owner")


class Blog(Base):
    __tablename__ = "blogs"
    created_at = Column(TIMESTAMP(timezone=True), nullable=False , server_default=text("now()"))
    id = Column(Integer, primary_key=True , index=True)
    title = Column(String)
    content=Column(String)
    owner_id = Column(Integer, ForeignKey('users.id'))
    owner = relationship("User", back_populates="blogs")
