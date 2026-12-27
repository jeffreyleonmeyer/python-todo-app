import os

FILEPATH = "todolist.txt"


def get_todos(file_path=FILEPATH):
    """ Read a text file and return the list of to-do items.
        Or return empty list if file doesn't exist.
    """
    try:
        with open(file_path, "r") as file:
            todos_local = file.readlines()
            return todos_local
    except FileNotFoundError:
        if not os.path.isfile(file_path):
            with open(file_path, "w") as file:
                pass
        return []

def write_todos(todos_arg, file_path=FILEPATH):
    """ Write the to-do items list to a text file. """
    with open(file_path, "w") as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print("Module cannot be executed directly.")