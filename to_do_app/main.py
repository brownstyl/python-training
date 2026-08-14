
from datetime import datetime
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
            time_stamp = datetime.now().strftime("%Y-%M-%D %H:%M:%S")
            with open("file.txt", "a") as write_to_file:
                writing_to_file = write_to_file.write(f'written on: {time_stamp} \n {str(add_task)} \n \n')

            print("====successfully added===")
            print()

    elif choice == "2":
        with open("file.txt", "r") as read_from_file:
            file_content = read_from_file.read()
            print(file_content)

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
        