import os
import state

def run(args):
    try:
        files = os.listdir(state.current_directory)
        for file in files:
            full_path = os.path.join(state.current_directory, file)
            if os.path.isdir(full_path):
                print(f"[DIR] {file}")
            else:
                print(f"      {file}")
    except Exception as e:
        print(f"Erreur : {e}")
