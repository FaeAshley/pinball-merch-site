import pytest
from flask_backend.app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as c:
        yield c

def test_hello(client):
    resp = client.get("/hello")
    assert resp.status_code == 200
    assert resp.get_json()["message"].startswith("Hello, Fae")