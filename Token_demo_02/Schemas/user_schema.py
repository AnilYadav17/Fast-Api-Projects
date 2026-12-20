from pydantic import BaseModel

class UserCreate(BaseModel):
    username:str
    password:str

class UserUpdate(BaseModel):
    username:str
    password:str

class PostBasicResponse(BaseModel):
    id:int
    title:str
    description:str

class UserResponse(BaseModel):
    id:int
    username:str
    role: str
    posts:list[PostBasicResponse]
