import pytest
from utils.api_client import PetStoreAPI

@pytest.fixture
def api_client():
    """Фикстура для создания API клиента"""
    return PetStoreAPI()

@pytest.fixture
def pet_data():
    """Фикстура с тестовыми данными питомца"""
    return {
        "id": 12345,
        "category": {
            "id": 1,
            "name": "dogs"
        },
        "name": "Rex",
        "photoUrls": [
            "string"
        ],
        "tags": [
            {
                "id": 1,
                "name": "friendly"
            }
        ],
        "status": "available"
    }

@pytest.fixture
def updated_pet_data():
    """Фикстура с обновленными данными питомца"""
    return {
        "id": 12345,
        "category": {
            "id": 1,
            "name": "dogs"
        },
        "name": "Rex Updated",
        "photoUrls": [
            "string_updated"
        ],
        "tags": [
            {
                "id": 1,
                "name": "very_friendly"
            }
        ],
        "status": "sold"
    }
