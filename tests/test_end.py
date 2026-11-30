# tests/test_app.py
from src.app import app


def test_root_returns_200():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, world!"}