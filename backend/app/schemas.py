class OrderItemOut(BaseModel):
    product_id: int
    quantity: int
    price_each: float

    class Config:
        orm_mode = True

class OrderOut(BaseModel):
    id: int
    total_amount: float
    status: str
    items: list[OrderItemOut] = []

    class Config:
        orm_mode = True
