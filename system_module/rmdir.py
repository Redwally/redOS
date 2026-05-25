import os
import state
import shutil
from utils import info



def run(args):
    if not args:
        print("Usage: rm <file>")
        return 
    current_file = os.path.abspath(__file__)
    
    file_path = os.path.join(state.current_directory, args[0])

    try:
        shutil.rmtree(file_path)
        print(f"Folder deleted: {args[0]}")
    except FileNotFoundError:
        print(f"{args[0]} does not exist.")
    except Exception as e:
        print(f"Error deleting file: {e}")

