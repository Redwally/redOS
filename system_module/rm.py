import os
import state
from utils import info



def run(args):
    if not args:
        print("Usage: rm <file>")
        return 
    current_file = os.path.abspath(__file__)
    

    file_path = os.path.join(state.current_directory, args[0])

    try:
        os.remove(file_path)
        print(f"File deleted: {args[0]}")
    except FileNotFoundError:
        print(f"{args[0]} does not exist.")
    except IsADirectoryError:
        print(f"{args[0]} is a directory. Use rmdir to remove directories.")
    except Exception as e:
        print(f"Error deleting file: {e}")
