# from functions import get_todos, write_todos - ok for a few functions, import is better for many functions
import functions
import time #python implicit module
#if functions was in another directory this would be from dir import functions

now=time.strftime("%b %d %Y")
print(now)

user_prompt="Do you want to add an item (add + task), show he list (show), mark as complete (done), replace and item (edit) or end (exit)?"
todos=[]
user_action="start"

while user_action != "exit":
    user_action = input(user_prompt)
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo=user_action[4:] + "\n"

        todos= functions.get_todos()

        todos.append(todo)

        functions.write_todos(todos)

    elif user_action.startswith("show"):
        todos= functions.get_todos()

        for index,item in enumerate(todos):
            item=item.strip('\n')
            row=f"{index +1}- {item}"
            print(row)

    elif user_action.startswith("edit"):
        try:
            number=int(user_action[5:])
            number=number-1

            todos= functions.get_todos()

            new_todo=input("What is the new item?")
            todos[number]=new_todo + "\n"

            functions.write_todos(todos)

        except ValueError:
            print("Invalid input")
            continue

    elif user_action.startswith("done"):
        try:
            number = int(user_action[5:])
            number = number - 1

            todos= functions.get_todos()
            todo_to_remove=todos[number].strip('\n')
            todos.pop(number)

            functions.write_todos(todos)

            print(f"Todo {todo_to_remove} was removed from the list.")
        except IndexError:
            print("Out of range of list")
            continue

    elif "exit" in user_action:
        break

    else:
        print("Invalid input. Please try again. ")

print("Bye")