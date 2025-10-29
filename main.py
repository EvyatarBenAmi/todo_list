from create import add_task
from show import   get_user_choice, show_all_tasks

def main() -> None:

    todo_list = []

    while True:

        choice = get_user_choice()

        if choice == "1":
            txt = input("Write task: ")
            add_task(todo_list, txt)
            print("The task add successfully!")

        elif choice == "2":
            show_all_tasks(todo_list)

        elif choice == "3":
            break
          
        else:
            print("Wrong choice, please choose again.")
    return None
main()