# cd backend\app\tests
# pytest -v test.py

from backend.app.main import app
from fastapi.testclient import TestClient


client = TestClient(app)

def test_main():
    response = client.get("/")
    assert response.status_code == 200

def test_unsuccessfully_login():
    data = {
        "id": 0,
        "username": "askhdjkAHSD",
        "password": "42123213",
        "email": "",
        "book": ""
    }

    response = client.post("login", json=data)
    assert response.status_code == 200

def test_success_login():
    data = {
        "id": 0,
        "username": "CocoJambo",
        "password": "123",
        "email": "",
        "book": ""
        }

    response = client.post("login", json=data)
    assert response.status_code == 200

def test_logout():
    response = client.get("/logout")
    assert response.status_code == 200

def test_get_all_books():
    response = client.get("/get-all-books")
    assert response.status_code == 200

def test_get_book():
    response = client.get("/get-book/1")
    assert response.status_code == 200

def test_get_photo():
    response = client.get("/get-photo/1")
    assert response.status_code == 200

def test_add_book():
    data = {
        "id": 1,
        "title": "Test",
        "author": "Test",
        "pages": 0,
        "photo": ""
    }

    response = client.post("/add-book", json=data)
    assert response.status_code == 200

def test_update_book():
    data = {
        "id": 1,
        "title": "Test2",
        "author": "Test2",
        "pages": 0,
        "photo": None
    }

    response = client.put("/update-book/1", json=data)
    assert response.status_code == 200

def test_delete_book():
    data = {
        "session_id": None
    }
    response = client.delete("/delete-book/1")
    assert response.status_code == 200









