import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_shorten_url(client):
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    assert res.status_code == 201
    data = res.get_json()
    assert "short_code" in data
    assert "short_url" in data

def test_redirect_url(client):
    # First, create a short URL
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    short_code = res.get_json()["short_code"]

    # Then, redirect
    res = client.get(f"/{short_code}", follow_redirects=False)
    assert res.status_code == 302

def test_invalid_url(client):
    res = client.post('/api/shorten', json={"url": "invalid-url"})
    assert res.status_code == 400

def test_missing_url(client):
    res = client.post('/api/shorten', json={})
    assert res.status_code == 400

def test_url_stats(client):
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    short_code = res.get_json()["short_code"]

    client.get(f"/{short_code}")  # simulate redirect (1 click)
    res = client.get(f"/api/stats/{short_code}")
    stats = res.get_json()

    assert res.status_code == 200
    assert stats['clicks'] == 1
    assert stats['url'] == "https://example.com"
