import os
import state
import shutil
from driver import info


def description():
    return "Remove a directory and its contents from the virtual filesystem."


def run(args):
    if not args:
        print("Usage: rm <file>")
        return 
    current_file = os.path.abspath(__file__)
    
    file_path = state.resolve_virtual_path(args[0])

    try:
        shutil.rmtree(file_path)
        print(f"Folder deleted: {args[0]}")
    except FileNotFoundError:
        print(f"{args[0]} does not exist.")
    except Exception as e:
        print(f"Error deleting file: {e}")

