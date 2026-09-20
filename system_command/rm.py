import os
import state
from driver import info


def description():
    return "Remove a file from the virtual filesystem."


def run(args):
    if not args:
        print("Usage: rm <file>")
        return 
    current_file = os.path.abspath(__file__)
    

    file_path = state.resolve_virtual_path(args[0])

    try:
        os.remove(file_path)
        print(f"File deleted: {args[0]}")
    except FileNotFoundError:
        print(f"{args[0]} does not exist.")
    except IsADirectoryError:
        print(f"{args[0]} is a directory. Use rmdir to remove directories.")
    except Exception as e:
        print(f"Error deleting file: {e}")
