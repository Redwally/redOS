import os
import sys


def description():
    return "Print the current user name."


def run(args):
    print(f"You are: {os.getlogin()}")
