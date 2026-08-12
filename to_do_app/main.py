task = []

while True:
    print("1. Add Task")
    print("2. View task")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")
    choice = input("Chose an option: ")
    if choice == "1":
        print("What is on your mind to add do today?...")
        add_task = input("Write something on your mind here... : ")
        if add_task == "":
            print("you've entered an empty word.. please input something.")
            continue
        else:
            add_task.sorted(key=lambda x: x.upper())
            task.append(add_task)
            print("====successfully added===")
            print(task)

    elif choice == "2":
        print("level 2")

    elif choice == "3":
        print("level 3")

    elif choice == "4":
        print("level 4")

    elif choice == "5":
        print("goodbye, see ya next time...")
        break
    else:
        print("you've selected and invalid input.")
        continue
        