import system_command
import importlib
import sys

def handle_command(command_line):
    separate = command_line.strip().split()
    
    if not separate:
        return
    
    cmd = str(separate[0]).lower()
    args = separate[1:]
    
    print(f"cmd: {cmd}, args: {args}")

    try:
        module = importlib.import_module(f"system_command.{cmd}")
        module.run(args)
        del sys.modules[f"system_command.{cmd}"]
    except ModuleNotFoundError:
        try:
            module = importlib.import_module(f"module.{cmd}")
            module.run(args)
            del sys.modules[f"module.{cmd}"]
        except ModuleNotFoundError:
            print(f"unknown command: {cmd}")
    except Exception as e:
        print(f"Error with the command {cmd} : {e}")


    

