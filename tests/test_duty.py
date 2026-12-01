import pytest
from fastapi.testclient import TestClient
from app.main import app, calculate_duty


def test_calculate_duty_valid():
    assert calculate_duty(1000.0, "electronics") == 100.0
    assert calculate_duty(200.0, "CLOTHING") == 30.0


def test_calculate_duty_zero():
    assert calculate_duty(0.0, "food") == 0.0


def test_calculate_duty_negative_raises_value_error():
    with pytest.raises(ValueError, match="меньше 0"):
        calculate_duty(-10.0, "electronics")


def test_calculate_duty_unknown_category():
    with pytest.raises(KeyError):
        calculate_duty(500.0, "unknown_group")


def test_api_endpoint_negative_returns_400():
    client = TestClient(app)
    resp = client.post("/calculate-duty", json={"import_amount": -1, "category": "food"})
    assert resp.status_code == 400


def test_api_endpoint_success():
    client = TestClient(app)
    resp = client.post("/calculate-duty", json={"import_amount": 1000, "category": "food"})
    assert resp.status_code == 200
    assert resp.json()["duty_amount"] == 50.0