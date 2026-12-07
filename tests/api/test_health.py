def test_health(system_client):
    response = system_client.health()
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_db(system_client):
    response = system_client.health_db()
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "connected"}
