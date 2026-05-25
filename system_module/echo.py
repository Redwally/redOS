def run(args):
    if not args or args[0] == "":
        print("Usage: echo <text>")
        return

    print(args[0])