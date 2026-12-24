from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends
from Models.user_model import User
from Services.userservice import UserService
from Database.database import get_db
from Schemas.user_schema import UserCreate,UserResponse,UserUpdate
from Exceptions.exceptions import UserAlreadyExistsException,UserNotFoundException
from Exceptions.exception_handler import user_already_exists_handler 
router = APIRouter()

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    service  = UserService(db)
    new_user = service.create_user(user)
    return new_user