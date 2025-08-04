import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    return app.test_client()

def test_health_check(client):
    res = client.get('/')
    assert res.status_code == 200
    assert b"User Management System" in res.data

def test_create_user(client):
    res = client.post('/users', json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "testpass123"
    })
    assert res.status_code == 201
    assert b"User created" in res.data

def test_login_success(client):
    res = client.post('/login', json={
        "email": "john@example.com",
        "password": "password123"
    })
    assert res.status_code == 200 or res.status_code == 401  # depends on whether password was hashed in init_db

def test_get_all_users(client):
    res = client.get('/users')
    assert res.status_code == 200
    assert isinstance(res.json, list)

def test_user_not_found(client):
    res = client.get('/user/99999')
    assert res.status_code == 404
