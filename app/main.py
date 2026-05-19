from fastapi import FastAPI, Depends 
from app.database import engine 
from app import models
from app.oauth2 import get_current_user
from app.routes import blog , auth
import time
from app.exceptions import BlogNotFoundException, UnauthorizedBlogAccess
from fastapi.responses import JSONResponse
import time

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(blog.router)
app.include_router(auth.router)

@app.get('/')
def home():
    return {"message" : "fetched all blogs"}

@app.get("/protected")
def protected_route(current_user:int=Depends(get_current_user)):
    return {"Message": "You are authenticated",
            "email": current_user.email}
 

@app.exception_handler(BlogNotFoundException)
def blog_not_found(request , exc):
    return JSONResponse(status_code=404,content={"message": f"blog with id {exc.blog_id} not found"})


@app.exception_handler(UnauthorizedBlogAccess)
def unauthorizd_blog_access(request , exc):
    return JSONResponse(status_code=403 , content= {"message": "You are not authorized"})


@app.middleware("http")
async def log_request_time(request , call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"request took {process_time:.4f} seconds")
    return response

