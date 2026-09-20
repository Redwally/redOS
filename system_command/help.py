import importlib
import os
import inspect
import sys

# Codes de couleurs ANSI (Style Terminal Linux)
C_RESET  = "\033[0m"
C_BOLD   = "\033[1m"
C_RED    = "\033[1;31m"
C_GREEN  = "\033[1;32m"
C_YELLOW = "\033[1;33m"
C_CYAN   = "\033[1;36m"
C_GRAY   = "\033[0;90m"


def description():
    return "Display information about built-in commands and system utilities."


def get_terminal_size_safe():
    try:
        return os.get_terminal_size()
    except OSError:
        return os.terminal_size((80, 24))


def _load_command_module(name):
    """Tente de charger le module depuis system_command puis module."""
    for folder in ["system_command", "module"]:
        try:
            return importlib.import_module(f"{folder}.{name}")
        except ModuleNotFoundError:
            continue
    return None


def _print_manual(command_name):
    """Affiche le manuel d'une commande au format Man Page / Bash Help."""
    module = _load_command_module(command_name)
    
    if module is None:
        print(f"bash: help: no help topics match `{command_name}'. Try `help`.")
        return

    # Si le module possède une fonction help(), on l'exécute directement
    if hasattr(module, "help") and callable(module.help):
        module.help()
        return

    # Sinon, affichage structuré type Man Page Linux (NAME, SYNOPSIS, DESCRIPTION)
    desc = getattr(module, "description", lambda: "No description available.")()
    
    print(f"{C_BOLD}NAME{C_RESET}")
    print(f"       {command_name} - {desc}\n")
    print(f"{C_BOLD}SYNOPSIS{C_RESET}")
    print(f"       {C_GREEN}{command_name}{C_RESET} [OPTION]... [ARGUMENT]...\n")
    print(f"{C_BOLD}DESCRIPTION{C_RESET}")
    print(f"       {desc}")


def list_command_files():
    """Affiche la liste des commandes disponibles alignées en colonnes."""
    cols, _ = get_terminal_size_safe()

    print(f"{C_BOLD}RedOs Shell, help utility{C_RESET}")
    print(f"These shell commands are defined internally. Type `{C_GREEN}help name{C_RESET}` for more information.\n")
    print(f"{C_BOLD}Available commands:{C_RESET}\n")

    found_commands = []
    scanned_modules = set()

    # Parcours des dossiers de modules
    for folder in ["system_command", "module"]:
        if os.path.exists(folder):
            for file in os.listdir(folder):
                if file.endswith(".py") and not file.startswith("__"):
                    cmd = file[:-3]
                    if cmd not in scanned_modules:
                        scanned_modules.add(cmd)
                        module = _load_command_module(cmd)
                        summary = getattr(module, "description", lambda: "")() if module else ""
                        found_commands.append((cmd, summary))

    if not found_commands:
        print(f"       {C_GRAY}No commands found.{C_RESET}")
        return

    # Tri par ordre alphabétique
    found_commands.sort(key=lambda x: x[0])

    # Calcul dynamique de la largeur des colonnes
    max_len = max(len(cmd) for cmd, _ in found_commands)
    col_width = max(max_len + 4, 18)

    # Affichage aligné
    for cmd, summary in found_commands:
        colored_cmd = f"{C_GREEN}{cmd.ljust(col_width)}{C_RESET}"
        colored_summary = f"{C_GRAY}{summary}{C_RESET}" if summary else ""
        print(f"  {colored_cmd} {colored_summary}")


def run(args):
    if not args or args[0] == "":
        list_command_files()
        print()
        return

    for command_name in args:
        _print_manual(command_name)
        print()