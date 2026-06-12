import json
import os

class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class User(Person):
    def __init__(self, name, email):
        super().__init__(name, email)

    def to_dict(self):
        return {"name": self.name, "email": self.email}

class Project:
    def __init__(self, title, description, due_date, user_name):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.user_name = user_name

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "user_name": self.user_name
        }

class Task:
    def __init__(self, title, project_title, assigned_to, status="incomplete"):
        self.title = title
        self.project_title = project_title
        self.assigned_to = assigned_to
        self._status = status

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, new_status):
        if new_status in ["incomplete", "complete"]:
            self._status = new_status

    def to_dict(self):
        return {
            "title": self.title,
            "project_title": self.project_title,
            "assigned_to": self.assigned_to,
            "status": self._status
        }

class DataManager:
    DATA_FILE = os.path.join("data", "storage.json")

    @classmethod
    def load_data(cls):
        if not os.path.exists(cls.DATA_FILE):
            return {"users": [], "projects": [], "tasks": []}
        
        try:
            with open(cls.DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {"users": [], "projects": [], "tasks": []}

    @classmethod
    def save_data(cls, data):
        os.makedirs(os.path.dirname(cls.DATA_FILE), exist_ok=True)
        with open(cls.DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)