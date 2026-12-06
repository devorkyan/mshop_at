from src.clients.base import BaseClient


class SystemClient(BaseClient):
    """Методы проверки состояния системы."""

    def health(self):
        return self.request("GET", "/health")

    def health_db(self):
        return self.request("GET", "/health/db")
