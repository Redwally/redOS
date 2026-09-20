import os


def description():
    return "Clear the terminal screen."


def run(args):
    os.system('cls' if os.name == 'nt' else 'clear')