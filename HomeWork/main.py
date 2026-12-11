from fastapi import FastAPI, status, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Product,User
from routers import user,product

app = FastAPI()
app.include_router(user.router)
app.include_router(product.router)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Welcome to the API"}
