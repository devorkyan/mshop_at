from src.clients.base import BaseClient


class AuthClient(BaseClient):
    def register(self, payload: dict):
        return self.request("POST", "/auth/register", json=payload)

    def login(self, email: str, password: str):
        return self.request("POST", "/auth/login", json={"email": email, "password": password})
