from fastapi import FastAPI
from Database.database import Base, engine
from Models.user_model import User
from Models.post_model import Post
from Routers import user_router , post_router, admin_router
from Exceptions.exceptions import UserAlreadyExistsException
from Exceptions.exception_handler import user_already_exists_handler

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(post_router.router)
app.include_router(user_router.router)
app.include_router(admin_router.router)

app.add_exception_handler(UserAlreadyExistsException,user_already_exists_handler)





@app.get("/")
def root():
    return {"message": "Hello World"}