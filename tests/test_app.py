import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
from app import app

def test_home_page():
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200
        assert b"RetailMart" in response.data

def test_health_endpoint():
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json["status"] == "healthy"

def test_add_to_cart():
    app.config["TESTING"] = True
    with app.test_client() as client:
        response = client.post("/cart/add/1")
        assert response.status_code == 302
        assert client.get("/cart").status_code == 200
