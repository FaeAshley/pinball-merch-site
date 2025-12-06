from flask_backend.app import app, db, User
import pytest


@pytest.fixture
def client():
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["TESTING"] = True

    with app.app_context():
        # ensure a clean DB for each test
        db.drop_all()
        db.create_all()

        # seed only once per fresh DB
        db.session.add(User(email="fae@gmail.com"))
        db.session.commit()

        with app.test_client() as client:
            yield client

def test_hello(client):
    resp = client.get("/hello")
    assert resp.status_code == 200
    assert "Hello" in resp.get_json()["message"]

def test_users(client):
    resp = client.get("/users")
    data = resp.get_json()
    assert resp.status_code == 200
    assert any(u["email"] == "fae@gmail.com" for u in data["users"])