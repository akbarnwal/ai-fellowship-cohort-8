import pytest
from fastapi.testclient import TestClient

from backend.main import app
from backend.service import reset_employees

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_data_before_each_test():
    """Give each test the same predictable starting data."""
    reset_employees()

def test_list_employees_returns_seed_data():
    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json()) == 3
    
def test_get_all_employees_returns_having_data():
    response = client.get("/get_all_employees")
    assert response.status_code == 200
    assert len(response.json()) == 3    
    
def test_get_all_employees_returns_having_zero_data():
    response = client.get("/get_all_employees")
    assert response.status_code == 200
    assert len(response.json()) == 0       

def test_create_employee_returns_201():
    payload = {
        "name": "Meera",
        "department": "Engineering",
        "salary": 55000,
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 201
    assert response.json()["name"] == "Meera"
    assert response.json()["id"] == 4

def test_invalid_salary_returns_422():
    payload = {
        "name": "Kiran",
        "department": "HR",
        "salary": -100,
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 422

def test_duplicate_employee_returns_409():
    payload = {
        "name": "Aanya",
        "department": "Engineering",
        "salary": 80000,
    }

    response = client.post("/employees", json=payload)

    assert response.status_code == 409
    assert "already exists" in response.json()["detail"]

def test_search_filters_employees():
    response = client.get("/employees", params={"search": "finance"})

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Rohan"

def test_delete_employee_returns_204():
    response = client.delete("/employees/1")

    assert response.status_code == 204

    missing_response = client.get("/employees/1")
    assert missing_response.status_code == 404