from random import choice, randint
from uuid import uuid4


def smartphone_payload(**overrides) -> dict:
    """Данные нового смартфона. Название модели уникальное: по нему тесты находят и удаляют свои данные."""
    data = {
        "brand": choice(["Apple", "Samsung", "Xiaomi"]),
        "model": f"AT-Phone {uuid4().hex[:8]}",
        "price": 1000.50,
        "stock": 5,
        "os": choice(["Android", "iOS"]),
        "ram_gb": choice([4, 8, 12]),
        "storage_gb": choice([128, 256]),
        "screen_inches": 6.1,
        "color": "Black",
    }
    return data | overrides


def laptop_payload(**overrides) -> dict:
    data = {
        "brand": choice(["Lenovo", "ASUS", "HP"]),
        "model": f"AT-Laptop {uuid4().hex[:8]}",
        "price": 50000.00,
        "stock": 5,
        "cpu": "Intel Core i5-1335U",
        "gpu": "Intel Iris Xe Graphics",
        "ram_gb": choice([8, 16]),
        "storage_gb": choice([256, 512]),
        "screen_inches": 14.0,
    }
    return data | overrides
