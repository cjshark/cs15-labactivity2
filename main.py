class ToDoList:
    def __init__(self):
        self.tasks = []  # List to store tasks

    def add_task(self, task_name):
        if task_name == "":
            raise ValueError("Task name cannot be empty.")
        self.tasks.append({"task": task_name, "completed": False})
        print(f"Task '{task_name}' added.")

    def complete_task(self, task_index):
        if task_index < 0 or task_index >= len(self.tasks):
            raise IndexError("Task index out of range.")
        self.tasks[task_index]["completed"] = True
        print(f"Task {task_index + 1} marked as completed.")

    def delete_task(self, task_index):
        if task_index < 0 or task_index >= len(self.tasks):
            raise IndexError("Task index out of range.")
        removed_task = self.tasks.pop(task_index)
        print(f"Task '{removed_task['task']}' has been deleted.")

    def show_tasks(self):
        if not self.tasks:
            print("No tasks in the list.")
        else:
            for index, task in enumerate(self.tasks, 1):
                status = "Completed" if task["completed"] else "Pending"
                print(f"{index}. {task['task']} - {status}")

# Main Program
def main():
    todo_list = ToDoList()
    
    while True:
        print("\n1. Add Task")
        print("2. Complete Task")
        print("3. Delete Task")
        print("4. Show Tasks")
        print("5. Exit")
        
        try:
            choice = int(input("Choose an option (1-5): "))
            
            if choice == 1:
                task_name = input("Enter the task name: ")
                todo_list.add_task(task_name)
            
            elif choice == 2:
                todo_list.show_tasks()
                task_index = int(input("Enter the task number to mark as complete: ")) - 1
                todo_list.complete_task(task_index)
                
            elif choice == 3:
                todo_list.show_tasks()
                task_index = int(input("Enter the task number to delete: ")) - 1
                todo_list.delete_task(task_index)
                
            elif choice == 4:
                todo_list.show_tasks()
            
            elif choice == 5:
                print("Exiting the To-Do List App. Goodbye!")
                break
            
            else:
                print("Invalid choice. Please select a valid option.")
        
        except ValueError as e:
            print(f"Error: {e}")
        
        except IndexError as e:
            print(f"Error: {e}")
        
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
