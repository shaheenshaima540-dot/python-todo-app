tasks = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added ✔️")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet ⚠️")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete ⚠️")
        else:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
            idx = int(input("Enter task number to delete: "))
            if 0 < idx <= len(tasks):
                removed = tasks.pop(idx - 1)
                print(f"Deleted: {removed} 🗑️")
            else:
                print("Invalid number ❌")

    elif choice == "4":
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice ❌")
