from sqlalchemy.orm import Session
from app import models , schemas
from sqlalchemy.orm import joinedload
from app.exceptions import BlogNotFoundException, UnauthorizedBlogAccess

def create_blog(blog :schemas.BlogCreate, db :Session, current_user : models.User):
    new_blog = models.Blog(title=blog.title, content= blog.content, owner_id = current_user.id)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


def update_blog(id:int, updated_blog : schemas.BlogCreate , db: Session,current_user : models.User):

    blog_query = db.query(models.Blog).filter(models.Blog.id ==id )
    blog = blog_query.first()

    if not blog:
        raise BlogNotFoundException(id)
    
    if blog.owner_id != current_user.id:
        raise UnauthorizedBlogAccess()
    
    blog_query.update(updated_blog.model_dump())  #dict to model_dump
    db.commit()
    return blog_query.first()


def delete_blog(id:int, db :Session, current_user:models.User):
    blog_query = db.query(models.Blog).filter(models.Blog.id ==id)
    blog = blog_query.first()

    if not blog:
        raise BlogNotFoundException(id)
    if blog.owner_id != current_user.id:
        raise UnauthorizedBlogAccess()
    
    blog_query.delete(synchronize_session=False)
    db.commit()
    return {"message": "Blog Deleted"}


def get_blogs(db:Session , limit :int =5 , skip : int = 0, search: str =""):
    blogs = db.query(models.Blog).options(joinedload(models.Blog.owner)).filter(models.Blog.title.contains(search)).limit(limit).offset(skip).all()

    return blogs


def get_blog(id :int , db :Session):
    blog = db.query(models.Blog).filter(models.Blog.id==id).first()

    if not blog:
        raise BlogNotFoundException(id)
    
    return blog 