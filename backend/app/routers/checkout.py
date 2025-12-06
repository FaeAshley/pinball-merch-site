from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.db.session import get_db
from backend.app import models, schemas
from backend.app.auth import get_current_user

router = APIRouter()

@router.post("/checkout", response_model=schemas.OrderOut)
def checkout(
    db: Session = Depends(get_db),
    user: models.User = Depends(get_current_user),
):
    # 1. Get the user's cart
    cart = (
        db.query(models.Cart)
        .filter(models.Cart.user_id == user.id)
        .first()
    )

    if not cart or len(cart.items) == 0:
        raise HTTPException(status_code=400, detail="Your cart is empty.")

    # 2. Validate products + calculate totals
    total = 0
    for item in cart.items:
        product = (
            db.query(models.Product)
            .filter(models.Product.id == item.product_id)
            .first()
        )

        if not product:
            raise HTTPException(
                status_code=400,
                detail=f"Product with ID {item.product_id} no longer exists."
            )

        total += product.price * item.quantity

    # 3. Create the order
    order = models.Order(
        user_id=user.id,
        total_amount=total,
        status="pending",
    )
    db.add(order)
    db.commit()
    db.refresh(order)

    # 4. Create OrderItems
    for item in cart.items:
        product = (
            db.query(models.Product)
            .filter(models.Product.id == item.product_id)
            .first()
        )

        order_item = models.OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            price_each=product.price,
        )

        db.add(order_item)

    # 5. Clear the cart
    db.query(models.CartItem).filter(models.CartItem.cart_id == cart.id).delete()

    db.commit()

    return order
