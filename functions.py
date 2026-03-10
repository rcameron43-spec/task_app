def get_todos():
    """Opens a text file, reads content and returns that as a list"""
    with open('data.txt', 'r') as file:
        todos = file.readlines()
    return todos
    print(todos)

def write_todos(todos_arg):
    """Opens a text file and writes content of to do list to the file"""
    with open('data.txt', 'w') as file:
        file.writelines(todos_arg)
