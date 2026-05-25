from utils import info

def run(args):
    redv = info.RedOsversion
    kernv = info.kernelversion
    print(f"=======================\nRedOs Version: {redv} \nKernel Version: {kernv}\n=======================")