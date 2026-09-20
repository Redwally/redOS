import os
from startup import boot
from pkg import checker
from handlers import commands
from driver import info
from driver import video
import state

# Force the fake shell to operate inside its own virtual filesystem tree.
state.current_directory = state.VIRTUAL_FS_ROOT


def main():
    checker.check()
    video.clear_screen()
    boot.boot()

    while True:
        try:
            prompt_path = state.display_path()
            prompt = f"root@computer:{'~ ' if prompt_path == '/' else prompt_path}"
            line = input(prompt).strip()
            commands.handle_command(line)
        except (EOFError, KeyboardInterrupt):
            print("\nType exit to exit")


if __name__ == "__main__":
    main()
