import argparse
from tabulate import tabulate
from models.core_models import DataManager, User, Project, Task

def handle_add_user(args):
    data = DataManager.load_data()
    
    for u in data["users"]:
        if u["name"].lower() == args.name.lower():
            print(f"Error: User '{args.name}' already exists.")
            return

    new_user = User(args.name, args.email)
    data["users"].append(new_user.to_dict())
    DataManager.save_data(data)
    print(f"User '{args.name}' added successfully.")

def handle_add_project(args):
    data = DataManager.load_data()
    
    user_exists = any(u["name"].lower() == args.user.lower() for u in data["users"])
    if not user_exists:
        print(f"Error: User '{args.user}' does not exist. Create the user first.")
        return

    for p in data["projects"]:
        if p["title"].lower() == args.title.lower():
            print(f"Error: Project '{args.title}' already exists.")
            return

    new_project = Project(args.title, args.desc, args.due, args.user)
    data["projects"].append(new_project.to_dict())
    DataManager.save_data(data)
    print(f"Project '{args.title}' assigned to user '{args.user}' successfully.")

def handle_add_task(args):
    data = DataManager.load_data()
    
    proj_exists = any(p["title"].lower() == args.project.lower() for p in data["projects"])
    if not proj_exists:
        print(f"Error: Project '{args.project}' does not exist.")
        return

    new_task = Task(args.title, args.project, args.assignee)
    data["tasks"].append(new_task.to_dict())
    DataManager.save_data(data)
    print(f"Task '{args.title}' added to project '{args.project}'.")

def handle_list_projects(args):
    data = DataManager.load_data()
    projects = data["projects"]

    if args.user:
        projects = [p for p in projects if p["user_name"].lower() == args.user.lower()]

    if not projects:
        print("No projects found.")
        return

    table_data = [[p["title"], p["user_name"], p["due_date"], p["description"]] for p in projects]
    print(tabulate(table_data, headers=["Project Title", "Owner", "Due Date", "Description"], tablefmt="grid"))

def handle_list_tasks(args):
    data = DataManager.load_data()
    tasks = data["tasks"]

    if args.project:
        tasks = [t for t in tasks if t["project_title"].lower() == args.project.lower()]

    if not tasks:
        print("No tasks found.")
        return

    table_data = [[t["title"], t["project_title"], t["assigned_to"], t["status"]] for t in tasks]
    print(tabulate(table_data, headers=["Task Title", "Project", "Assigned To", "Status"], tablefmt="grid"))

def handle_complete_task(args):
    data = DataManager.load_data()
    found = False

    for t in data["tasks"]:
        if t["title"].lower() == args.title.lower() and t["project_title"].lower() == args.project.lower():
            task_obj = Task(t["title"], t["project_title"], t["assigned_to"], t["status"])
            task_obj.status = "complete"
            t["status"] = task_obj.status
            found = True
            break

    if found:
        DataManager.save_data(data)
        print(f"Task '{args.title}' in project '{args.project}' marked as complete.")
    else:
        print(f"Error: Task '{args.title}' not found in project '{args.project}'.")

def main():
    parser = argparse.ArgumentParser(description="Multi-User Project Management System CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add-user command
    p_add_user = subparsers.add_parser("add-user", help="Create a new system user")
    p_add_user.add_argument("--name", required=True, help="Username")
    p_add_user.add_argument("--email", required=True, help="User email address")
    p_add_user.set_defaults(func=handle_add_user)

    # add-project command
    p_add_proj = subparsers.add_parser("add-project", help="Create a new project for a user")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.add_argument("--desc", default="No description", help="Project description")
    p_add_proj.add_argument("--due", default="N/A", help="Project due date")
    p_add_proj.add_argument("--user", required=True, help="Username of the project owner")
    p_add_proj.set_defaults(func=handle_add_project)

    # add-task command
    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.add_argument("--project", required=True, help="Target project title")
    p_add_task.add_argument("--assignee", default="Unassigned", help="Contributor name")
    p_add_task.set_defaults(func=handle_add_task)

    # list-projects command
    p_list_proj = subparsers.add_parser("list-projects", help="List all projects or filter by user")
    p_list_proj.add_argument("--user", help="Filter projects by specific username")
    p_list_proj.set_defaults(func=handle_list_projects)

    # list-tasks command
    p_list_task = subparsers.add_parser("list-tasks", help="List all tasks or filter by project")
    p_list_task.add_argument("--project", help="Filter tasks by specific project title")
    p_list_task.set_defaults(func=handle_list_tasks)

    # complete-task command
    p_comp_task = subparsers.add_parser("complete-task", help="Mark a task as completed")
    p_comp_task.add_argument("--title", required=True, help="Task title")
    p_comp_task.add_argument("--project", required=True, help="Project title")
    p_comp_task.set_defaults(func=handle_complete_task)

    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()