
# Python Developer Internship
# Task 2: Console-Based To-Do List Application

FILE_NAME = "tasks.txt"


def load_tasks():
    """Load saved tasks from the text file."""
    try:
        with open(FILE_NAME, "r") as file:
            tasks = [line.strip() for line in file if line.strip()]
        return tasks

    except FileNotFoundError:
        return []


def save_tasks(tasks):
    """Save all tasks to the text file."""
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def add_task(tasks):
    task = input("Enter the task: ").strip()

    if not task:
        print("Task cannot be empty!")
        return

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\n===== YOUR TO-DO LIST =====")

    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")


def remove_task(tasks):
    view_tasks(tasks)

    if not tasks:
        return

    try:
        task_number = int(input("\nEnter task number to remove: "))

        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            save_tasks(tasks)

            print(f"Task removed: {removed_task}")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST APPLICATION =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            remove_task(tasks)

        elif choice == "4":
            print("Your tasks are saved. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1-4.")


if __name__ == "__main__":
    main()
