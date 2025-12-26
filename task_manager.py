# Task Manager CLI Application with OOP
from datetime import datetime


class Task:
    """Represents a single task with id, description, completion status, and timestamp"""
    
    def __init__(self, task_id, description):
        self.id = task_id
        self.description = description
        self.completed = False
        self.created_at = datetime.now()
    
    def __str__(self):
        status = "[✓]" if self.completed else "[ ]"
        return f"ID: {self.id} {status} {self.description} (Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"


class TaskManager:
    """Manages a collection of tasks"""
    
    def __init__(self):
        self.tasks = []
        self.next_id = 1
    
    def add_task(self, description):
        """Add a new task to the manager"""
        try:
            task = Task(self.next_id, description)
            self.tasks.append(task)
            self.next_id += 1
            return task
        except Exception as e:
            print(f"Error adding task: {e}")
            return None
    
    def list_tasks(self):
        """Return list of all tasks"""
        return self.tasks
    
    def complete_task(self, task_id):
        """Mark a task as completed by ID. Returns the task if found, None otherwise"""
        try:
            task = self.get_task_by_id(task_id)
            if task:
                task.completed = True
                return task
            return None
        except Exception as e:
            print(f"Error completing task: {e}")
            return None
    
    def delete_task(self, task_id):
        """Delete a task by ID. Returns the deleted task if found, None otherwise"""
        try:
            task = self.get_task_by_id(task_id)
            if task:
                self.tasks.remove(task)
                return task
            return None
        except Exception as e:
            print(f"Error deleting task: {e}")
            return None
    
    def get_task_by_id(self, task_id):
        """Get a task by its ID. Returns the task if found, None otherwise"""
        try:
            for task in self.tasks:
                if task.id == task_id:
                    return task
            return None
        except Exception as e:
            print(f"Error getting task: {e}")
            return None


def display_menu():
    print("\n=== Task Manager ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Complete")
    print("4. Delete Task")
    print("5. Exit")


# Initialize TaskManager with 3 hardcoded example tasks
manager = TaskManager()
manager.add_task("Buy groceries")
manager.add_task("Complete Python project")
manager.add_task("Call dentist")

def main():
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-5): ")
        
        if choice == '1':
            task = input("Enter task description: ")
            manager.add_task(task)
            print("Task added successfully!")
            
        elif choice == '2':
            tasks = manager.list_tasks()
            if len(tasks) == 0:
                print("\nNo tasks available.")
            else:
                print("\nYOUR TASKS:")
                for task in tasks:
                    print(task)
            
        elif choice == '3':
            tasks = manager.list_tasks()
            if len(tasks) == 0:
                print("\nNo tasks available.")
            else:
                print("\nYOUR TASKS:")
                for task in tasks:
                    print(task)
                try:
                    task_id = int(input("\nEnter task ID to mark as completed: "))
                    task = manager.complete_task(task_id)
                    if task:
                        print(f"Task '{task.description}' marked as completed!")
                    else:
                        print("Task ID not found.")
                except ValueError:
                    print("Please enter a valid task ID.")
                except Exception as e:
                    print(f"Error: {e}")
            
        elif choice == '4':
            tasks = manager.list_tasks()
            if len(tasks) == 0:
                print("\nNo tasks available.")
            else:
                print("\nYOUR TASKS:")
                for task in tasks:
                    print(task)
                try:
                    task_id = int(input("\nEnter task ID to delete: "))
                    task = manager.delete_task(task_id)
                    if task:
                        print(f"Task '{task.description}' deleted successfully!")
                    else:
                        print("Task ID not found.")
                except ValueError:
                    print("Please enter a valid task ID.")
                except Exception as e:
                    print(f"Error: {e}")
        
        elif choice == '5':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
