
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_llm():
    r = client.post("/v1/llm/chat", json={
        "model": "tiny",
        "messages": [{"role": "user", "content": "hello"}]
    })
    assert r.status_code == 200
