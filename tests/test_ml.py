
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ml():
    r = client.post("/v1/ml/predict", json={"text": "good product"})
    assert r.status_code == 200
