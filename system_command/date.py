from datetime import datetime


def description():
    return "Display the current date."


def run(args):
    today = datetime.today()
    print("Current date:", today.strftime("%d/%m/%Y"))