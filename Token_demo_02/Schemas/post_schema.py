from pydantic import BaseModel
from datetime import date


class PostCreate(BaseModel):
    title:str
    description:str
    upload_date:date

class PostUpdate(BaseModel):
    title:str
    description:str

class BasicUserResponse(BaseModel):
    id:int
    username:str

class PostResponse(BaseModel):
    id:int
    title:str
    description:str
    upload_date:date
    author:BasicUserResponse
