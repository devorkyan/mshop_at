import pytest

from src.models.product import Laptop

NOT_EXISTING_ID = 999_999_999


def test_list_matches_db(laptops_client, db):
    response = laptops_client.get_all()

    assert response.status_code == 200
    items = [Laptop(**item) for item in response.json()]
    count_in_db = db.execute("SELECT count(*) AS n FROM laptops").fetchone()["n"]
    assert len(items) == count_in_db


@pytest.mark.parametrize("brand", ["Lenovo", "lenovo"])
def test_filter_by_brand(laptops_client, brand):
    items = laptops_client.get_all(brand=brand).json()

    assert items
    assert all(item["brand"] == "Lenovo" for item in items)


def test_filter_by_min_ram(laptops_client):
    items = laptops_client.get_all(min_ram=32).json()

    assert items
    assert all(item["ram_gb"] >= 32 for item in items)


@pytest.mark.parametrize(
    "filters",
    [{"min_ram": 0}, {"min_price": -1}, {"max_price": 0}],
    ids=["zero_ram", "negative_min_price", "zero_max_price"],
)
def test_filter_validation(laptops_client, filters):
    assert laptops_client.get_all(**filters).status_code == 422


def test_get_by_id(laptops_client, laptop):
    response = laptops_client.get_by_id(laptop["id"])

    assert response.status_code == 200
    assert response.json() == laptop


def test_get_not_found(laptops_client):
    assert laptops_client.get_by_id(NOT_EXISTING_ID).status_code == 404


def test_create(laptops_client, laptop_data, admin_id):
    response = laptops_client.create(laptop_data, user_id=admin_id)

    assert response.status_code == 201
    assert Laptop(**response.json()).model == laptop_data["model"]


def test_create_without_gpu(laptops_client, laptop_data, admin_id):
    laptop_data["gpu"] = None

    response = laptops_client.create(laptop_data, user_id=admin_id)

    assert response.status_code == 201
    assert response.json()["gpu"] is None


def test_create_validation(laptops_client, laptop_data, admin_id):
    response = laptops_client.create(laptop_data | {"price": 0}, user_id=admin_id)
    assert response.status_code == 422


def test_update(laptops_client, laptop, admin_id):
    response = laptops_client.update(laptop["id"], {"stock": 9}, user_id=admin_id)

    assert response.status_code == 200
    assert response.json()["stock"] == 9


def test_delete_as_admin(laptops_client, laptop, admin_id):
    assert laptops_client.delete(laptop["id"], user_id=admin_id).status_code == 204
    assert laptops_client.get_by_id(laptop["id"]).status_code == 404


def test_delete_forbidden_for_regular_user(laptops_client, laptop, user):
    assert laptops_client.delete(laptop["id"], user_id=user["id"]).status_code == 403


def test_delete_laptop_in_cart(laptops_client, cart_client, laptop, user, admin_id):
    cart_client.add_item(user["id"], "laptop", laptop["id"])

    assert laptops_client.delete(laptop["id"], user_id=admin_id).status_code == 409


@pytest.mark.xfail(reason="BUG: создавать ноутбуки может кто угодно, даже без X-User-Id", strict=True)
def test_create_requires_admin(laptops_client, laptop_data):
    response = laptops_client.create(laptop_data)
    assert response.status_code == 401
