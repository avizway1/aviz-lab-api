import pytest

from app import app


@pytest.fixture
def client():
    return app.test_client()


def test_health(client):
    answer = client.get("/health")
    assert answer.status_code == 200
    assert answer.get_json() == {"status": "ok"}


def test_products(client):
    products = client.get("/api/products").get_json()
    assert len(products) == 3
    assert all(p["price"] > 0 for p in products)


def test_info(client):
    info = client.get("/api/info").get_json()
    assert {"version", "commit", "python"} <= info.keys()
