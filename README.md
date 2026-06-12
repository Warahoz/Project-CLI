# Multi-User Project Management CLI Tool

This application is a terminal-based project management platform built with Python. It allows administrators to track users, projects, and development tasks while keeping their connections structured and saving all data to a local file.

## Project Directory Layout

project_manager/
├── data/
│   └── storage.json       (Created automatically to hold your data records)
├── models/
│   ├── __init__.py        (Tells Python this folder is a package)
│   └── core_models.py     (Contains Person, User, Project, Task, and DataManager classes)
├── main.py                (The main program you run in the terminal)
├── test_project.py        (The file containing automated unit tests)
└── Pipfile                (Manages the project packages and virtual environment dependencies)

## System Setup Instructions

Open your terminal window and move into your project folder:
cd path/to/project_manager

Install the necessary external libraries directly using pipenv:
pipenv install tabulate pytest

Step inside the virtual environment wrapper before running the application:
pipenv shell

## Application Terminal Commands

### Add a User:
python main.py add-user --name "Alex" --email "alex@email.com"

### Add a Project:
python main.py add-project --user "Alex" --title "CLI Tool" --desc "Build tracking CLI" --due "2026-12-31"

### Add a Task:
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assignee "Alex"

### List All Projects:
python main.py list-projects
python main.py list-projects --user "Alex"   -> Searching/filtering projects by user

### Mark Task Complete:
python main.py complete-task --title "Implement add-task" --project "CLI Tool"

## Running Project Unit Tests

To confirm that the object properties and storage functions are operating correctly, execute the test suite using pytest inside your active pipenv shell:
pytest test_project.py