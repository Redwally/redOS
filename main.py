import os
from startup import boot
from pkg import checker
from handlers import commands
from utils import info
import state

def main():
    checker.check()
    boot.boot()
    

    while True:
        line = input(f"/ RedOs {info.RedOsversion} / {state.current_directory} >> ").strip()
        commands.handle_command(line)


if __name__ == "__main__":
    main()
