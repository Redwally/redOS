import os
import importlib
import subprocess
import sys

packages = [
    "matplotlib",
    "numpy",
    "requests",
    "asteval",
    "ping3"

    ]

def check_packages():
    for pkg in packages:
        try:
            importlib.import_module(pkg)
        except ImportError:
            return False
    return True

def install_packages(pkg):
    try:
        print(f"[+] Installing {pkg}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])
        print(f"[OK] Successfully installed {pkg}")
    except subprocess.CalledProcessError:
        print(f"[ERROR] Could not install {pkg}")

def install_all_packages():
    for pkg in packages:
        install_packages(pkg)  

def check():
    print("[INFO] package checking")
    if check_packages(): 
        return
    else:
        print("[ERROR] Some dependencies are not installed.")
        response = input("Do you want to install all the dependencies? (Y / N): ")
        if response.lower() == "y":
            install_all_packages()
        else:
            exit()


