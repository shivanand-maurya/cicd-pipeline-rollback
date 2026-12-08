from app import app

def test_health_endpoint():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"

def test_version_endpoint():
    response = app.test_client().get("/version")
    assert response.status_code == 200
    assert "version" in response.get_json()
