import os
import sys
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def run(args):
    print("GoodBye and see you again")
    time.sleep(1.5)

    clear_screen()
    
    sys.exit()