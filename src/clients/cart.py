from src.clients.base import BaseClient


class CartClient(BaseClient):
    def get(self, user_id: int | None):
        return self.request("GET", "/cart", user_id=user_id)

    def add_item(self, user_id: int | None, product_type: str, product_id: int, quantity: int = 1):
        payload = {"product_type": product_type, "product_id": product_id, "quantity": quantity}
        return self.request("POST", "/cart/items", json=payload, user_id=user_id)

    def update_item(self, user_id: int | None, item_id: int, quantity: int):
        return self.request("PATCH", f"/cart/items/{item_id}", json={"quantity": quantity}, user_id=user_id)

    def delete_item(self, user_id: int | None, item_id: int):
        return self.request("DELETE", f"/cart/items/{item_id}", user_id=user_id)

    def clear(self, user_id: int | None):
        return self.request("DELETE", "/cart", user_id=user_id)
