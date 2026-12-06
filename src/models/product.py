from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class Smartphone(BaseModel):
    id: int
    brand: str
    model: str
    price: Decimal
    stock: int
    os: str
    ram_gb: int
    storage_gb: int
    screen_inches: Decimal
    color: str | None
    created_at: datetime


class Laptop(BaseModel):
    id: int
    brand: str
    model: str
    price: Decimal
    stock: int
    cpu: str
    gpu: str | None
    ram_gb: int
    storage_gb: int
    screen_inches: Decimal
    created_at: datetime
