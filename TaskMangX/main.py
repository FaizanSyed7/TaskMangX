from task_dao import TaskDAO
from datetime import datetime

def is_valid_date(date_str):
    try:
        task_date = datetime.strptime(date_str, "%Y-%m-%d")
        if task_date < datetime.now():
            print("Error: The date cannot be in the past.")
            return False
        return True
    except ValueError:
        print("Error: Invalid date format. Please enter the date in YYYY-MM-DD format.")
        return False

def main_menu():
    while True:
        print("\nTaskMangX - Main Menu")
        print("1. Add Task")
        print("2. Retrieve All Tasks")
        print("3. Retrieve Task Based On Id")
        print("4. Delete Task")
        print("5. Update Task Date")
        print("6. Update Task Description")
        print("7. Update Task Priority")
        print("8. Update Task Status")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            while True:
                due_date = input("Enter task due date (YYYY-MM-DD): ")
                if is_valid_date(due_date):
                    break
            priority = input("Enter task priority: ")
            status = input("Enter task status: ")
            TaskDAO.add_task(title, description, due_date, priority, status)
            print("Added Successfully")
        elif choice == '2':
            tasks = TaskDAO.get_alltasks()
            for task in tasks:
                print(task)
        elif choice == '3':
            task_id = input("Enter task id to retrieve: ")
            task = TaskDAO.get_task(task_id)
            print(task)
        elif choice == '4':
            task_id = input("Enter task id to delete: ")
            TaskDAO.delete_task(task_id)
            print("Deleted Successfully ")
        elif choice == '5':
            task_id = input("Enter task id to update date: ")
            while True:
                new_date = input("Enter new due date (YYYY-MM-DD): ")
                if is_valid_date(new_date):
                    break
            TaskDAO.update_date(task_id, new_date)
            print("Updated Successfully")
        elif choice == '6':
            task_id = input("Enter task id to update description: ")
            new_description = input("Enter new description: ")
            TaskDAO.update_description(task_id, new_description)
            print("Updated Successfully")
        elif choice == '7':
            task_id = input("Enter task id to update priority: ")
            new_priority = input("Enter new priority: ")
            TaskDAO.update_priority(task_id, new_priority)
            print("Updated Successfully")
        elif choice == '8':
            task_id = input("Enter task id to update status: ")
            new_status = input("Enter new status: ")
            TaskDAO.update_status(task_id, new_status)
            print("Updated Successfully")
        elif choice == '9':
            print("Exiting TaskMangX...")
            break
        else:
            print("Invalid Choice")

main_menu()
