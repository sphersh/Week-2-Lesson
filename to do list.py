import json
import os

USERS_FILE = "users.json"

# Load users from file
def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as file:
        return json.load(file)

# Save users to file
def save_users(users):
    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)

# Register new user
def register(users):
    username = input("Enter a new username: ")
    if username in users:
        print("Username already exists!")
        return None
    password = input("Enter a password: ")
    users[username] = {"password": password, "tasks": []}
    save_users(users)
    print(f"User '{username}' registered successfully!")
    return username

# Login existing user
def login(users):
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username]["password"] == password:
        print(f"Welcome back, {username}!")
        return username
    else:
        print("Invalid username or password!")
        return None

# Show tasks
def show_tasks(user, users):
    tasks = users[user]["tasks"]
    if not tasks:
        print("\nYour to-do list is empty!")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

# Add a task
def add_task(user, users):
    task = input("Enter a new task: ")
    users[user]["tasks"].append(task)
    save_users(users)
    print(f"Task '{task}' added!")

# Delete a task
def delete_task(user, users):
    show_tasks(user, users)
    tasks = users[user]["tasks"]
    if tasks:
        try:
            task_num = int(input("Enter the task number to delete: "))
            if 1 <= task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                save_users(users)
                print(f"Task '{removed}' deleted!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

# Main To-Do list menu
def todo_menu(user, users):
    while True:
        print("\n=== TO-DO LIST MENU ===")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Delete task")
        print("4. Logout")
        
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            show_tasks(user, users)
        elif choice == '2':
            add_task(user, users)
        elif choice == '3':
            delete_task(user, users)
        elif choice == '4':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please enter 1-4.")

# Main app
def main():
    users = load_users()
    while True:
        print("\n=== WELCOME TO TODO APP ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            user = register(users)
            if user:
                todo_menu(user, users)
        elif choice == '2':
            user = login(users)
            if user:
                todo_menu(user, users)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-3.")

if __name__ == "__main__":
    main()
