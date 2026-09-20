import os
import state


def description():
    return "Display the contents of a file."


def run(args):
    if not args:
        print("Usage: cat <filename>")
        return

    file_path = state.resolve_virtual_path(args[0])

    if not os.path.isfile(file_path):
        print(f"{args[0]} is not a file or does not exist.")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            print(file.read())
    except Exception as e:
        print(f"Error reading file: {e}")
