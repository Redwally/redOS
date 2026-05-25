import os
import state


def run(args):
    if not args:
        print("Usage: cd <dossier>")
        return

    new_path = os.path.join(state.current_directory, args[0])
    if os.path.isdir(new_path):
        state.current_directory = os.path.abspath(new_path)
    else:
        print(f"Dossier introuvable : {args[0]}")