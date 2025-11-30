import requests
import json


class PetStoreAPI:
    """Класс для работы с API PetStore"""

    def __init__(self):
        self.base_url = "https://petstore.swagger.io/v2"
        self.headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

    def post(self, endpoint, data=None):
        """POST запрос"""
        url = f"{self.base_url}{endpoint}"
        response = requests.post(url, json=data, headers=self.headers)
        return response

    def get(self, endpoint):
        """GET запрос"""
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, headers=self.headers)
        return response

    def put(self, endpoint, data=None):
        """PUT запрос"""
        url = f"{self.base_url}{endpoint}"
        response = requests.put(url, json=data, headers=self.headers)
        return response

    def delete(self, endpoint):
        """DELETE запрос"""
        url = f"{self.base_url}{endpoint}"
        response = requests.delete(url, headers=self.headers)
        return response
