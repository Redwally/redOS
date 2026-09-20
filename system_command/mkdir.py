import os
import state


def description():
    return "Create one or more directories in the virtual filesystem."


def run(args):
    if not args:
        print("mkdir: missing operand")
        return

    parents = False
    verbose = False
    targets = []

    # Parse des arguments et des options (-p, -v, -pv, --parents, --verbose)
    for arg in args:
        if arg.startswith("-") and len(arg) > 1 and not arg.startswith("--"):
            for char in arg[1:]:
                if char == "p":
                    parents = True
                elif char == "v":
                    verbose = True
                else:
                    print(f"mkdir: invalid option -- '{char}'")
                    return
        elif arg == "--parents":
            parents = True
        elif arg == "--verbose":
            verbose = True
        else:
            targets.append(arg)

    if not targets:
        print("mkdir: missing operand")
        return

    # Création des dossiers
    for target in targets:
        filepath = state.resolve_virtual_path(target)

        try:
            if parents:
                if not os.path.exists(filepath):
                    os.makedirs(filepath, exist_ok=True)
                    if verbose:
                        print(f"mkdir: created directory '{target}'")
            else:
                os.mkdir(filepath)
                if verbose:
                    print(f"mkdir: created directory '{target}'")

        except FileExistsError:
            print(f"mkdir: cannot create directory '{target}': File exists")
        except FileNotFoundError:
            print(f"mkdir: cannot create directory '{target}': No such file or directory")
        except Exception as e:
            print(f"mkdir: cannot create directory '{target}': {e}")


def help():
    print("Create the DIRECTORY(ies), if they do not already exist.")
    print("\nUsage:")
    print("  mkdir [OPTION]... DIRECTORY...")
    print("\nOptions:")
    print("  -p, --parents  no error if existing, make parent directories as needed")
    print("  -v, --verbose  print a message for each created directory")
    print("\nExamples:")
    print("  mkdir my_folder")
    print("  mkdir -p path/to/nested/folder")
    print("  mkdir -pv folder1 folder2")