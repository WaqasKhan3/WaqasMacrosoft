import pytest
import requests
from config.config import Config

class TestReqResAPI:
    @pytest.fixture(autouse=True)
    def setup(self):
        self.config = Config()
        self.base_url = self.config.REQRES_URL
    
    def test_get_list_users(self):
        response = requests.get(f"{self.base_url}/users?page=2")
        
        assert response.status_code == 200
        assert response.json()["page"] == 2
        assert response.json()["per_page"] == 6
        assert response.json()["total"] == 12
        assert response.json()["total_pages"] == 2
        assert len(response.json()["data"]) == 6
        
        # Verify user data structure
        user = response.json()["data"][0]
        assert "id" in user
        assert "email" in user
        assert "first_name" in user
        assert "last_name" in user
        assert "avatar" in user
    
    def test_get_single_user(self):
        user_id = 2
        response = requests.get(f"{self.base_url}/users/{user_id}")
        
        assert response.status_code == 200
        assert response.json()["data"]["id"] == user_id
        assert response.json()["data"]["email"] == "janet.weaver@reqres.in"
        assert response.json()["data"]["first_name"] == "Janet"
        assert response.json()["data"]["last_name"] == "Weaver"
        assert "avatar" in response.json()["data"]
    
    def test_post_create_user(self):
        payload = {
            "name": "morpheus",
            "job": "leader"
        }
        response = requests.post(f"{self.base_url}/users", json=payload)
        
        assert response.status_code == 201
        assert response.json()["name"] == payload["name"]
        assert response.json()["job"] == payload["job"]
        assert "id" in response.json()
        assert "createdAt" in response.json()
    
    def test_get_single_user_not_found(self):
        user_id = 23
        response = requests.get(f"{self.base_url}/users/{user_id}")
        
        assert response.status_code == 404
        assert response.json() == {}