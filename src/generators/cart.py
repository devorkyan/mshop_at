"""Генератор данных для корзины."""


def cart_item_payload(product_type: str, product_id: int, quantity: int = 1) -> dict:
    return {"product_type": product_type, "product_id": product_id, "quantity": quantity}
