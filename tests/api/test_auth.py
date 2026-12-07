import pytest

from src.config import settings
from src.models.user import User


def test_register_success(auth_client, user_data):
    user_data["email"] = user_data["email"].upper()

    response = auth_client.register(user_data)

    assert response.status_code == 201
    user = User(**response.json())
    assert user.email == user_data["email"].lower()
    assert user.full_name == user_data["full_name"]
    assert user.role == "user"
    assert "password" not in response.text


def test_register_duplicate_email(auth_client, user):
    duplicate = {**user, "email": user["email"].upper()}

    response = auth_client.register(duplicate)

    assert response.status_code == 409


@pytest.mark.parametrize(
    "bad_field",
    [
        {"email": "not-an-email"},
        {"password": "12345"},
        {"full_name": ""},
    ],
    ids=["bad_email", "short_password", "empty_name"],
)
def test_register_validation(auth_client, user_data, bad_field):
    response = auth_client.register(user_data | bad_field)
    assert response.status_code == 422


def test_login_success(auth_client, user):
    response = auth_client.login(user["email"], user["password"])

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["user"]["id"] == user["id"]
    assert "password_hash" not in body["user"]


def test_login_admin(auth_client):
    response = auth_client.login(settings.admin_email, settings.admin_password)

    assert response.status_code == 200
    assert response.json()["user"]["role"] == "admin"


def test_login_wrong_password(auth_client, user):
    response = auth_client.login(user["email"], "wrong-password")
    assert response.status_code == 401


def test_login_unknown_email(auth_client):
    response = auth_client.login("nobody_autotest@mshop.com", "secret123")
    assert response.status_code == 401
