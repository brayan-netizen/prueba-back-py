from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def get_token():
    response = client.post("/login", data={
        "username": "admin",
        "password": "admin123"
    })
    return response.json()["access_token"]

def test_create_and_get_product():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}
    product_data = {
        "name": "Test Product",
        "description": "Test Desc",
        "price": 10.99,
        "stock": 5
    }
    create_resp = client.post("/products", json=product_data, headers=headers)
    assert create_resp.status_code == 201
    product_id = create_resp.json()["id"]

    get_resp = client.get(f"/products/{product_id}", headers=headers)
    assert get_resp.status_code == 200
    assert get_resp.json()["name"] == "Test Product"

def test_list_products():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/products", headers=headers)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
