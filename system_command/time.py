import time


def description():
    return "Display the current system time."


def run(args):
    timeact = time.strftime("%H:%M:%S")
    print(f"Current time: {timeact}")