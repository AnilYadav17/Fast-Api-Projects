from schemas import UserResponse,UserSchema
from fastapi import APIRouter,status,Depends
from sqlalchemy.orm import Session
from models import User
from database import get_db

router = APIRouter(prefix="/user")

@router.get("/",status_code=status.HTTP_200_OK,response_model=list[UserResponse])
def get_all_user(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=UserSchema)
def create_user(user:UserSchema,db: Session = Depends(get_db)):
    new_user = User(
        name = user.name,
        password=user.password,
        email=user.email
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/{user_id}",status_code=status.HTTP_200_OK,response_model=UserResponse)
def read_user(user_id:int):
    return {
        "message":f"display one user {user_id}"
    }