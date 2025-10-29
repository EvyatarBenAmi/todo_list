def show_all_tasks(tasks: list) -> None:

    if len(tasks) == 0 : 
        print("The tasks list is empty.")

    else:
        for i in range(len(tasks)):

            print(f"{i + 1}. {tasks[i]}")

    return None

def get_user_choice() -> str:

    choice = input("Choice: \n 1) Add task. \n 2) Show all tasks. \n 3) Exit.\n")
    
    # if choice != "1" and  choice !="2" and choice != "3":
    #     print("Wrong choice, please choose again.")
        # get_user_choice()
    return choice

