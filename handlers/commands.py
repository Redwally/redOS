import system_module
import importlib
import sys

def handle_command(command_line):
    separate = command_line.strip().split()
    if not separate:
        return
    
    cmd = separate[0]
    args = separate[1:]

    try:
        module = importlib.import_module(f"system_module.{cmd}")
        module.run(args)
        del sys.modules[f"system_module.{cmd}"]
    except ModuleNotFoundError:
        try:
            module = importlib.import_module(f"module.{cmd}")
            module.run(args)
            del sys.modules[f"module.{cmd}"]
        except ModuleNotFoundError:
            print(f"unknown command: {cmd}")
    except Exception as e:
        print(f"Error with the command {cmd} : {e}")


    

