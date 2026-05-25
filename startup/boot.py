import os
import time
from utils import info

logo = r"""
 _______                   __   ______            
/       \                 /  | /      \           
$$$$$$$  |  ______    ____$$ |/$$$$$$  |  _______ 
$$ |__$$ | /      \  /    $$ |$$ |  $$ | /       |
$$    $$< /$$$$$$  |/$$$$$$$ |$$ |  $$ |/$$$$$$$/ 
$$$$$$$  |$$    $$ |$$ |  $$ |$$ |  $$ |$$      \ 
$$ |  $$ |$$$$$$$$/ $$ \__$$ |$$ \__$$ | $$$$$$  |
$$ |  $$ |$$       |$$    $$ |$$    $$/ /     $$/ 
$$/   $$/  $$$$$$$/  $$$$$$$/  $$$$$$/  $$$$$$$/  
"""


def get_terminal_size_safe():
    try:
        return os.get_terminal_size()
    except OSError:
        return os.terminal_size((80, 24))

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def loading_bar(duration=6):
    cols, lines = get_terminal_size_safe()
    bar_width = min(40, cols - 20)
    

    for i in range(bar_width + 1):
        cols, lines = get_terminal_size_safe()
        bar_width = min(40, cols - 20)
        perc = round(i / bar_width *100)
        bar = "=" * i + "_" * (bar_width - i)
        text = f"RedOs version : {info.RedOsversion} -- Kernel version : {info.kernelversion}"
        
        clear_screen()
        
        show_center_logo()
        print("\n" * 3)  # Revient à la ligne 5 fois



        print(f"Loading: [{bar}] {perc}%".center(cols))
        print(text.center(cols),)
        time.sleep(duration / bar_width)

    



def show_center_logo():
    try:
        columns, line = get_terminal_size_safe()
    except OSError:
        columns = 80  # Valeur par défaut si la taille n'est pas dispo

    for line in logo.strip("\n").split("\n"):
        print(line.center(columns))

def show_message():
    cols, lines = get_terminal_size_safe()
    print(f"Welcome to RedOs".center(cols))

def boot():
    clear_screen()
    show_center_logo()
    loading_bar()
    show_message()
    print("\n"*3)
    

