import os
import stat
import time
import state

# Codes de couleurs ANSI (standard Linux)
COLOR_DIR = "\033[1;34m"   # Bleu gras pour les dossiers
COLOR_EXEC = "\033[1;32m"  # Vert gras pour les fichiers exécutables
COLOR_LINK = "\033[1;36m"  # Cyan gras pour les liens symboliques
COLOR_RESET = "\033[0m"    # Réinitialisation de la couleur


def get_colored_name(full_path, name):
    """Applique la couleur et le suffixe selon le type de fichier."""
    if os.path.islink(full_path):
        return f"{COLOR_LINK}{name}{COLOR_RESET}"
    elif os.path.isdir(full_path):
        return f"{COLOR_DIR}{name}/{COLOR_RESET}"
    elif os.access(full_path, os.X_OK):
        return f"{COLOR_EXEC}{name}{COLOR_RESET}"
    return name


def description():
    return "List the files and folders in the current or given directory."


def run(args):
    try:
        path = state.current_directory
        options = []
        user_paths = []

        for arg in args:
            if arg.startswith("-"):
                options.append(arg)
            else:
                user_paths.append(arg)

        if user_paths:
            raw_path = user_paths[0]
            resolved = state.resolve_virtual_path(raw_path)
            if not os.path.isdir(resolved):
                print(f"ls: cannot access '{raw_path}': No such file or directory")
                return
            path = resolved

        files = sorted(os.listdir(path))

        if "-l" in options:
            for file in files:
                full_path = os.path.join(path, file)
                info = os.stat(full_path)

                permissions = stat.filemode(info.st_mode)
                size = info.st_size
                mtime = time.strftime("%b %d %H:%M", time.localtime(info.st_mtime))
                colored_name = get_colored_name(full_path, file)

                print(f"{permissions}  {size:>8} B  {mtime}  {colored_name}")
        else:
            items = [
                get_colored_name(os.path.join(path, f), f)
                for f in files
            ]
            print("  ".join(items))

    except Exception as e:
        print(f"Error: {e}")