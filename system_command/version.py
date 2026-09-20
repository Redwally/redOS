from driver import info


def description():
    return "Show the RedOS version and kernel version."


def run(args):
    redv = info.RedOsversion
    kernv = info.kernelversion
    print(f"=======================\nRedOS Version: {redv}\nKernel Version: {kernv}\n=======================")