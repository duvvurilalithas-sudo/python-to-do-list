tasks = []

# Load tasks from file if available
try:
    file = open("tasks.txt", "r")
    for line in file:
        tasks.append(line.strip())
    file.close()
except FileNotFoundError:
    pass

while True:

    print("\n===== TO DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        task = input("Enter task: ")
        tasks.append(task)

        print("Task added successfully!")

    elif choice == "2":

        if len(tasks) == 0:
            print("No tasks found.")

        else:
            print("\nYour Tasks:")
            count = 1

            for task in tasks:
                print(str(count) + ". " + task)
                count += 1

    elif choice == "3":

        if len(tasks) == 0:
            print("No tasks to remove.")

        else:
            print("\nYour Tasks:")

            count = 1
            for task in tasks:
                print(str(count) + ". " + task)
                count += 1

            num = int(input("Enter task number to remove: "))

            if num >= 1 and num <= len(tasks):
                removed_task = tasks.pop(num - 1)
                print(removed_task, "removed successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":

        file = open("tasks.txt", "w")

        for task in tasks:
            file.write(task + "\n")

        file.close()

        print("Tasks saved successfully.")
        print("Thank You!")
        break

    else:
        print("Invalid choice. Please try again.")
