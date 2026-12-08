import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from fastapi.testclient import TestClient
from app import app, activities

client = TestClient(app)


def test_get_activities():
    response = client.get("/activities")
    assert response.status_code == 200
    data = response.json()
    assert "Chess Club" in data
    assert len(data) >= 9


def test_signup_and_duplicate():
    activities["Chess Club"]["participants"] = []
    response = client.post("/activities/Chess Club/signup", params={"email": "test@example.com"})
    assert response.status_code == 200
    duplicate = client.post("/activities/Chess Club/signup", params={"email": "test@example.com"})
    assert duplicate.status_code == 400


def test_unregister():
    activities["Chess Club"]["participants"] = ["test@example.com"]
    response = client.delete("/activities/Chess Club/signup", params={"email": "test@example.com"})
    assert response.status_code == 200
    assert "test@example.com" not in activities["Chess Club"]["participants"]
