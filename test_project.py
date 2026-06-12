import os
import json
import pytest
from models.core_models import DataManager, User, Task

@pytest.fixture(autouse=True)
def setup_test_env(monkeypatch):
    test_file = os.path.join("data", "test_storage.json")
    monkeypatch.setattr(DataManager, "DATA_FILE", test_file)
    if os.path.exists(test_file):
        os.remove(test_file)
    yield
    if os.path.exists(test_file):
        os.remove(test_file)

def test_user_creation():
    user = User("Bob", "bob@example.com")
    assert user.name == "Bob"
    assert user.email == "bob@example.com"
    assert user.to_dict() == {"name": "Bob", "email": "bob@example.com"}

def test_task_status_property():
    task = Task("Fix Bug", "App", "Alice")
    assert task.status == "incomplete"
    
    task.status = "complete"
    assert task.status == "complete"
    
    task.status = "invalid_status"
    assert task.status == "complete"

def test_data_manager_save_and_load():
    initial_data = {
        "users": [{"name": "Bob", "email": "bob@example.com"}],
        "projects": [],
        "tasks": []
    }
    DataManager.save_data(initial_data)
    loaded_data = DataManager.load_data()
    assert loaded_data["users"][0]["name"] == "Bob"