from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel


class CartItem(BaseModel):
    id: int
    product_type: Literal["smartphone", "laptop"]
    product_id: int
    brand: str
    model: str
    unit_price: Decimal
    quantity: int
    line_total: Decimal


class Cart(BaseModel):
    id: int
    user_id: int
    created_at: datetime
    items: list[CartItem]
    total_items: int
    total_price: Decimal
