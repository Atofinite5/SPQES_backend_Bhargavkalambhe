from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_submit_high_quality_provider():
    payload = {
        "provider_id": "P001",
        "years_of_experience": 10.0,      # >8 -> 25 pts
        "completed_projects": 60,         # >50 -> 25 pts
        "primary_skill_level": "Expert",  # Expert -> 20 pts
        "client_rating": 5.0,             # 5.0 -> 20 pts
        "profile_completeness": 100.0     # 100% -> 10 pts
    }
    response = client.post("/submit", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["quality_score"] == 100.0
    assert data["quality_category"] == "High"
    assert data["breakdown"]["experience_score"] == 25.0

def test_submit_low_quality_provider():
    payload = {
        "provider_id": "P002",
        "years_of_experience": 0.5,       # <1 -> 5 pts
        "completed_projects": 2,          # <=5 -> 5 pts
        "primary_skill_level": "Junior",  # Junior -> 5 pts
        "client_rating": 2.5,             # 2.5 * 4 -> 10 pts
        "profile_completeness": 50.0      # 50/10 -> 5 pts
    }
    # Total: 5+5+5+10+5 = 30
    response = client.post("/submit", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["quality_score"] == 30.0
    assert data["quality_category"] == "Low"

def test_fetch_provider():
    # Ensure P001 exists from previous test? 
    # Tests might not share state if client is recreated or DB is reset. 
    # But here `fake_db` is global in `main.py`, so it persists in memory for the process.
    # However, for safety, let's submit again.
    payload = {
        "provider_id": "P003",
        "years_of_experience": 4.0,       # 15 pts
        "completed_projects": 15,         # 15 pts
        "primary_skill_level": "Advanced",# 15 pts
        "client_rating": 4.0,             # 16 pts
        "profile_completeness": 80.0      # 8 pts
    }
    # Total: 69 -> Medium (Max for medium)
    client.post("/submit", json=payload)
    
    response = client.get("/fetch/P003")
    assert response.status_code == 200
    data = response.json()
    assert data["provider_id"] == "P003"
    assert data["quality_score"] == 69.0
    assert data["quality_category"] == "Medium"

def test_invalid_input():
    payload = {
        "provider_id": "P004",
        "years_of_experience": -1, # Invalid
        "completed_projects": 10,
        "primary_skill_level": "Junior",
        "client_rating": 4.0,
        "profile_completeness": 50.0
    }
    response = client.post("/submit", json=payload)
    assert response.status_code == 422
