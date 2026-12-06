from uuid import uuid4

from faker import Faker

fake = Faker("ru_RU")


def user_payload(**overrides) -> dict:
    """Данные нового пользователя. Email всегда уникальный, чтобы тесты не мешали друг другу."""
    data = {
        "email": f"autotest_{uuid4().hex[:12]}@mshop.com",
        "password": "secret123",
        "full_name": fake.name(),
    }
    return data | overrides
