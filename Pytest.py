from fastapi.testclient import TestClient
from API_testing import app

client = TestClient(app)

# Test Home API
def test_home():
    response = client.get("/")
    # status code check
    assert response.status_code == 200
    # response data check
    assert response.json() == {"message":"Hello Mohit"}
    
# Test Add API
def test_add():
    response = client.get("/add?a=5&b=4")
    
    assert response.status_code == 200
    
    assert response.json() == {"result":8}