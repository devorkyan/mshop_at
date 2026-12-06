from src.clients.base import BaseClient


class ProductsClient(BaseClient):
    """Общие методы каталога товаров."""

    path = ""

    def get_all(self, **filters):
        return self.request("GET", self.path, params=filters)

    def get_by_id(self, product_id: int):
        return self.request("GET", f"{self.path}/{product_id}")

    def create(self, payload: dict, user_id: int | None = None):
        return self.request("POST", self.path, json=payload, user_id=user_id)

    def update(self, product_id: int, payload: dict, user_id: int | None = None):
        return self.request("PATCH", f"{self.path}/{product_id}", json=payload, user_id=user_id)

    def delete(self, product_id: int, user_id: int | None = None):
        return self.request("DELETE", f"{self.path}/{product_id}", user_id=user_id)


class SmartphonesClient(ProductsClient):
    path = "/smartphones"


class LaptopsClient(ProductsClient):
    path = "/laptops"
