"""Общие фикстуры."""
import psycopg
import pytest
from psycopg.rows import dict_row

from src.clients.auth import AuthClient
from src.clients.cart import CartClient
from src.clients.products import LaptopsClient, SmartphonesClient
from src.clients.system import SystemClient
from src.config import settings
from src.generators.product import laptop_payload, smartphone_payload
from src.generators.user import user_payload


@pytest.fixture(scope="session")
def system_client():
    client = SystemClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_client():
    client = AuthClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def smartphones_client():
    client = SmartphonesClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def laptops_client():
    client = LaptopsClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def cart_client():
    client = CartClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def db():
    connection = psycopg.connect(settings.database_url, row_factory=dict_row, autocommit=True)
    yield connection
    connection.close()


@pytest.fixture
def db_rollback():
    connection = psycopg.connect(settings.database_url, row_factory=dict_row)
    yield connection
    connection.rollback()
    connection.close()


@pytest.fixture(scope="session")
def admin_id() -> int:
    return settings.admin_id


@pytest.fixture
def user_data(db):
    data = user_payload()
    yield data
    db.execute("DELETE FROM users WHERE LOWER(email) = LOWER(%s)", (data["email"],))


@pytest.fixture
def create_user(auth_client, db):
    emails = []

    def _create() -> dict:
        data = user_payload()
        response = auth_client.register(data)
        response.raise_for_status()
        emails.append(data["email"])
        return data | {"id": response.json()["id"]}

    yield _create

    for email in emails:
        db.execute("DELETE FROM users WHERE email = %s", (email,))


@pytest.fixture
def user(create_user) -> dict:
    return create_user()


@pytest.fixture
def other_user(create_user) -> dict:
    return create_user()


@pytest.fixture
def smartphone_data(db):
    data = smartphone_payload()
    yield data
    db.execute(
        "DELETE FROM cart_items WHERE smartphone_id IN (SELECT id FROM smartphones WHERE model = %s)",
        (data["model"],),
    )
    db.execute("DELETE FROM smartphones WHERE model = %s", (data["model"],))


@pytest.fixture
def smartphone(smartphones_client, smartphone_data, admin_id) -> dict:
    response = smartphones_client.create(smartphone_data, user_id=admin_id)
    response.raise_for_status()
    return response.json()


@pytest.fixture
def laptop_data(db):
    data = laptop_payload()
    yield data
    db.execute(
        "DELETE FROM cart_items WHERE laptop_id IN (SELECT id FROM laptops WHERE model = %s)",
        (data["model"],),
    )
    db.execute("DELETE FROM laptops WHERE model = %s", (data["model"],))


@pytest.fixture
def laptop(laptops_client, laptop_data, admin_id) -> dict:
    response = laptops_client.create(laptop_data, user_id=admin_id)
    response.raise_for_status()
    return response.json()
