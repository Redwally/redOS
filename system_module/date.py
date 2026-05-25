from datetime import datetime

def run(args):
    today = datetime.today()
    print("Current date :", today.strftime("%d/%m/%Y"))