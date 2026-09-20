import importlib
import os
import sys
import time
import io
from contextlib import redirect_stdout

# Codes de couleurs et styles ANSI
C_RESET     = "\033[0m"
C_BOLD      = "\033[1m"
C_UNDERLINE = "\033[4m"
C_GREEN     = "\033[1;32m"
C_GRAY      = "\033[0;90m"


def description():
    return "Display the manual page for a command."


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


def print_header(cmd_name):
    cols, _ = get_terminal_size_safe()
    tag = f"{cmd_name.upper()}(1)"
    center = "User Commands"
    
    side_len = len(tag)
    center_padding = max(1, (cols - (side_len * 2) - len(center)) // 2)
    header = f"{tag}{' ' * center_padding}{center}{' ' * center_padding}{tag}"
    print(f"{C_BOLD}{header}{C_RESET}\n")
    return tag


def print_footer(tag):
    cols, _ = get_terminal_size_safe()
    footer_left = "RedOs 1.0"
    footer_center = time.strftime("%B %Y")
    pad = max(1, (cols - len(footer_left) - len(footer_center) - len(tag)) // 2)
    footer = f"{footer_left}{' ' * pad}{footer_center}{' ' * pad}{tag}"
    print(f"\n{C_BOLD}{footer}{C_RESET}")


def print_section(title, text):
    """Affiche une section structurée Man Page avec un retrait de 7 espaces."""
    print(f"{C_BOLD}{title}{C_RESET}")
    for line in text.strip().split("\n"):
        print(f"       {line}")
    print()


def show_man_page(cmd_name, module):
    """Génère une page de manuel unique et correctement mise en page."""
    tag = print_header(cmd_name)

    # 1. Section NAME
    cmd_desc = getattr(module, "description", lambda: "No description available.")()
    print_section("NAME", f"{cmd_name} - {cmd_desc}")

    # 2. Section SYNOPSIS
    synopsis = getattr(module, "synopsis", f"{cmd_name} [OPTION]... [ARGUMENT]...")
    print_section("SYNOPSIS", f"{C_BOLD}{synopsis}{C_RESET}")

    # 3. Section DESCRIPTION
    print(f"{C_BOLD}DESCRIPTION{C_RESET}")
    if hasattr(module, "help") and callable(module.help) and cmd_name != "man":
        # Capture la sortie de help() pour la formater proprement avec indentation
        buf = io.StringIO()
        with redirect_stdout(buf):
            module.help()
        help_output = buf.getvalue()

        for line in help_output.strip().split("\n"):
            print(f"       {line}")
        print()
    else:
        print(f"       {cmd_desc}\n")

    # 4. Section EXAMPLES (si le module en définit)
    if hasattr(module, "examples"):
        examples_text = module.examples() if callable(module.examples) else str(module.examples)
        print_section("EXAMPLES", examples_text)

    # Pied de page
    print_footer(tag)


def run(args):
    if not args or not args[0]:
        print("What manual page do you want?")
        print("For example, try 'man man'.")
        return

    cmd_name = args[0].lower()
    module = _load_command_module(cmd_name)

    if module is None:
        print(f"No manual entry for {cmd_name}")
        return

    show_man_page(cmd_name, module)


def help():
    """Aide simplifiée décrivant la commande man."""
    print("man formats and displays the on-line manual pages for RedOs commands.")
    print("\nUsage:")
    print("  man <command>")
    print("\nExamples:")
    print("  man echo")
    print("  man mkdir")