from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session

from schemas import ProductResponse, ProductSchema
from database import get_db
from models import Product

router = APIRouter(prefix="/product")


# GET ALL PRODUCTS
@router.get("/", response_model=list[ProductResponse])
def get_all(db: Session = Depends(get_db)):

    products = db.query(Product).all()

    return products


# CREATE PRODUCT
@router.post(
    "/",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def add_product(
    product: ProductSchema,
    db: Session = Depends(get_db)
):

    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# GET PRODUCT BY ID
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int,db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Product not found")
    return product