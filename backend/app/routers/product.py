from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app import models, schemas
from fastapi import Depends

router = APIRouter()

@router.get("/products/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
