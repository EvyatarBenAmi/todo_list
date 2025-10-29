def show_all_tasks(tasks: list) -> None:

    if len(tasks) == 0 : 
        print("The tasks list is empty.")

    else:
        for i in range(len(tasks)):

            print(f"{i + 1}. {tasks[i]}")

    return None
# show_all_tasks(["A","B","C","D"])

def get_user_choice() -> str:

    choice = input("Choice: \n 1) Add task. \n 2) Show all tasks. \n 3) Exit.")
    
    if choice != "1" and  choice !="2" and choice != "3":
        get_user_choice()
        
    return choice

# get_user_choice()