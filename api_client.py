import requests
from config.config import Config

class APIClient:
    def __init__(self):
        self.config = Config()
        self.base_url = self.config.REQRES_URL
        self.session = requests.Session()
    
    def get(self, endpoint, params=None):
        url = f"{self.base_url}/{endpoint}"
        response = self.session.get(url, params=params)
        return response
    
    def post(self, endpoint, data=None, json=None):
        url = f"{self.base_url}/{endpoint}"
        response = self.session.post(url, data=data, json=json)
        return response
    
    def put(self, endpoint, data=None, json=None):
        url = f"{self.base_url}/{endpoint}"
        response = self.session.put(url, data=data, json=json)
        return response
    
    def delete(self, endpoint):
        url = f"{self.base_url}/{endpoint}"
        response = self.session.delete(url)
        return response