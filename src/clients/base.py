import allure
import httpx

from config import settings


class BaseClient:
    """Общий класс для всех клиентов."""

    def __init__(self):
        self._http = httpx.Client(base_url=settings.base_url, timeout=settings.request_timeout)

    def close(self):
        self._http.close()

    def request(self, method: str, path: str, user_id: int | None = None, **kwargs) -> httpx.Response:
        headers = {}
        if user_id is not None:
            headers["X-User-Id"] = str(user_id)
        with allure.step(f"{method} {path}"):
            return self._http.request(method, path, headers=headers, **kwargs)
