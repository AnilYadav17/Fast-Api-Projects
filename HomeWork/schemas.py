from pydantic import BaseModel, ConfigDict


# Used when creating a product
class ProductSchema(BaseModel):
    name: str
    description: str
    price: int


# Used when returning a product
class ProductResponse(BaseModel):
    id: int
    name: str



class UserSchema(BaseModel):
    name: str
    address: str
    password: str


class UserResponse(BaseModel):
    id : int
    name: str
