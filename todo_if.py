user_prompt="Do you want to add an item (add + task), show he list (show), mark as complete (done), replace and item (edit) or end (exit)?"
todos=[]
user_action="start"

while user_action != "exit":
    user_action = input(user_prompt)
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo=user_action[4:] + "\n"

        with open('data.txt','r') as file:
            todos=file.readlines()

        todos.append(todo + "\n")

        with open('data.txt','w') as file:
            file.writelines(todos)

    elif user_action.startswith("show"):
        with open('data.txt', 'r') as file:
            todos = file.readlines()

        for index,item in enumerate(todos):
            item=item.strip('\n')
            row=f"{index +1}- {item}"
            print(row)

    elif user_action.startswith("edit"):
        try:
            number=int(user_action[5:])
            number=number-1

            with open('data.txt', 'r') as file:
                todos = file.readlines()
                new_todo=input("What is the new item?")
                todos[number]=new_todo + "\n"

            with open('data.txt','w') as file:
                file.writelines(todos)
        except ValueError:
            print("Invalid input")
            continue

    elif user_action.startswith("done"):
        try:
            number = int(user_action[5:])
            number = number - 1

            with open('data.txt','r') as file:
                todos = file.readlines()
            todo_to_remove=todos[index].strip('\n')
            todos.pop(index)

            with open('data.txt','w') as file:
                file.writelines(todos)

            print(f"Todo {todo_to_remove} was removed from the list.")
        except IndexError:
            print("Out of range of list")
            continue

    elif "exit" in user_action:
        break

    else:
        print("Invalid input. Please try again. ")

print("Bye")