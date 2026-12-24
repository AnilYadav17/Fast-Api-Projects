from pydantic import BaseModel, ConfigDict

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

    model_config = ConfigDict(from_attributes=True)

class UserResponse(BaseModel):
    id:int
    username:str
    role: str
    posts:list[PostBasicResponse]

    model_config = ConfigDict(from_attributes=True)
