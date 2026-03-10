user_prompt="Do you want to add an item (add), show he list (show), mark as complete (done), replace and item (edit) or end (exit)?"
todos=[]
user_action="start"

while user_action != "exit":
    user_action = input(user_prompt)
    user_action = user_action.strip()
    match user_action:
        case "add":
            todo=input("Enter the item to add: ") + "\n"

            with open('data.txt','r') as file:
                todos=file.readlines()

            todos.append(todo)

            with open('data.txt','w') as file:
                file.writelines(todos)

        case "show":
            with open('data.txt', 'r') as file:
                todos = file.readlines()

            for index,item in enumerate(todos):
                item=item.strip('\n')
                row=f"{index +1}- {item}"
                print(row)

        case "edit":
            for item in todos:
                print(item.strip('\n'))
            number=int(input("Enter the number of the item you want to edit: "))-1
            new_todo=input("Enter the new item: ")

            with open('data.txt', 'r') as file:
                todos = file.readlines()

            todos[number]=new_todo + "\n"

            with open('data.txt','w') as file:
                file.writelines(todos)

            print(todos)

        case "done":
            number=int(input("Enter the number of the item you want to mark as done: "))
            index = number - 1

            with open('data.txt','r') as file:
                todos = file.readlines()
            todo_to_remove=todos[index].strip('\n')
            todos.pop(index)

            with open('data.txt','w') as file:
                file.writelines(todos)

            print(f"Todo {todo_to_remove} was removed from the list.")

        case "exit":
            break

        case _:
            print("Sorry, that is not a valid action")

print("Bye")