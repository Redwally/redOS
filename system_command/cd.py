import os
import state


def description():
    return "Change the current directory inside the virtual filesystem."


def run(args):
    if not args:
        print("Usage: cd <directory>")
        return

    target = args[0]
    if target in (".", ""):
        state.current_directory = state.VIRTUAL_FS_ROOT
        return

    new_path = state.resolve_virtual_path(target)
    try:
        virtual_root = os.path.abspath(state.VIRTUAL_FS_ROOT)
        if os.path.commonpath([virtual_root, os.path.abspath(new_path)]) != virtual_root:
            print(f"Access denied: {args[0]}")
            return
        if os.path.isdir(new_path):
            state.current_directory = new_path
        else:
            print(f"Directory not found: {args[0]}")
    except ValueError:
        print(f"Access denied: {args[0]}")