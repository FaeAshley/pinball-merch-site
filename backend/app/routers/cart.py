from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.db.session import get_db
from backend.app import models, schemas
from backend.app.auth import get_current_user

router = APIRouter()

@router.get("/cart", response_model=schemas.CartOut)
def get_cart(
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user),
):
    cart = (
        db.query(models.Cart)
        .filter(models.Cart.user_id == user.id)
        .first()
    )

    if not cart:
        # create an empty cart for first-time users
        cart = models.Cart(user_id=user.id)
        db.add(cart)
        db.commit()
        db.refresh(cart)

    return cart
