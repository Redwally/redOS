import importlib
import os
import inspect
import sys

def get_terminal_size_safe():
    try:
        return os.get_terminal_size()
    except OSError:
        return os.terminal_size((80, 24))

def list_command_files(folder, title):
    cols, _ = get_terminal_size_safe()
    print("=" * cols)
    print(title.center(cols))
    print("=" * cols)

    try:
        files = os.listdir(folder)
        commands = [f[:-3] for f in files if f.endswith(".py") and f != "__init__.py"]
        if commands:
            for cmd in commands:
                print(f"- {cmd}".center(cols))
        else:
            print("No commands found.".center(cols))
    except FileNotFoundError:
        print(f"Folder '{folder}' not found.".center(cols))

def run(args):
    cols, _ = get_terminal_size_safe()

    if not args or args[0] == "":
        print()
        list_command_files("system_module", "System commands")
        print()
        list_command_files("module", "External module")
        print()
        return
    else:
        try:
            module = importlib.import_module(f"system_module.{args[0]}")
            
            module.help()
            del sys.modules[f"system_module.{args[0]}"]
            
        except ModuleNotFoundError:
            try:
                module = importlib.import_module(f"module.{args[0]}")
                module.help()
                del sys.modules[f"module.{args[0]}"]
            except ModuleNotFoundError:
                print(f"No module named '{args[0]}")
            
            
