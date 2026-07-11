to_do_list = []  # each task is a dict: {"task": str, "status": str}


def add():
    task = input("enter new task: ")
    status = "pending"
    to_do_list.append({"task": task, "status": status})


def view():
    if not to_do_list:
        print("\nNo tasks yet.\n")
        return

    print("\nindex   task                 status")
    for index, item in enumerate(to_do_list, 1):
        print(index, "    ", item["task"], "   ", item["status"])
    print()


def remove():
    if not to_do_list:
        print("\nNo tasks to remove.\n")
        return

    idx = int(input("enter index of task you want to remove: "))
    idxn = idx - 1

    if 0 <= idxn < len(to_do_list):
        removed = to_do_list.pop(idxn)
        print(f"Removed: {removed['task']}\n")
    else:
        print("Invalid index.\n")


def mark():
    if not to_do_list:
        print("\nNo tasks to mark.\n")
        return

    idx = int(input("enter index of task you want to mark as completed: "))
    idxn = idx - 1

    if 0 <= idxn < len(to_do_list):
        to_do_list[idxn]["status"] = "completed"
        print(f"Marked '{to_do_list[idxn]['task']}' as completed.\n")
    else:
        print("Invalid index.\n")


while True:
    print(""" WELCOME TO MY TO_DO_LIST APPLICATION

        1.  ADD A NEW TASK
        2.  VIEW ALL TASKS
        3.  REMOVE THE TASK
        4.  MARK THE TASK AS COMPLETED
        5.  QUIT

    """)

    try:
        choice = int(input("enter your choice(1-5): "))
    except ValueError:
        print("enter valid choice")
        continue

    if choice == 1:
        add()

    elif choice == 2:
        view()

    elif choice == 3:
        remove()

    elif choice == 4:
        mark()

    elif choice == 5:
        print("quitting the application")
        break

    else:
        print("enter valid choice")