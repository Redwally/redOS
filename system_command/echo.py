import os
import state


def description():
    return "Print text to the screen or redirect it to a file."


def run(args):
    if not args:
        print()
        return

    no_newline = False
    enable_escapes = False
    output_file = None
    mode = "w"

    # 1. Extraction des redirections (> ou >>)
    clean_args = []
    i = 0
    while i < len(args):
        if args[i] in (">", ">>"):
            mode = "w" if args[i] == ">" else "a"
            if i + 1 < len(args):
                output_file = args[i + 1]
                i += 2
                continue
            else:
                print("bash: syntax error near unexpected token 'newline'")
                return
        clean_args.append(args[i])
        i += 1

    # 2. Traitement des options (-n, -e, -E)
    idx = 0
    while idx < len(clean_args):
        arg = clean_args[idx]
        if arg.startswith("-") and len(arg) > 1 and all(c in "neE" for c in arg[1:]):
            if "n" in arg[1:]:
                no_newline = True
            if "e" in arg[1:]:
                enable_escapes = True
            if "E" in arg[1:]:
                enable_escapes = False
            idx += 1
        else:
            break

    # 3. Assemblage du texte
    text = " ".join(clean_args[idx:])

    if enable_escapes:
        text = (
            text.replace("\\n", "\n")
            .replace("\\t", "\t")
            .replace("\\r", "\r")
            .replace("\\\\", "\\")
            .replace("\\a", "\a")
            .replace("\\b", "\b")
        )

    if not no_newline:
        text += "\n"

    # 4. Écriture dans un fichier ou affichage écran
    if output_file:
        try:
            filepath = state.resolve_virtual_path(output_file)
            with open(filepath, mode, encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            print(f"echo: {output_file}: {e}")
    else:
        print(text, end="")


def help():
    print("Write arguments to standard output or to a file.")
    print("\nUsage:")
    print("  echo [OPTION]... [STRING]... [OPERATOR FILE]")
    print("\nOptions:")
    print("  -n    Do not output the trailing newline")
    print("  -e    Enable interpretation of backslash escapes (\\n, \\t, etc.)")
    print("  -E    Disable interpretation of backslash escapes (default)")
    print("\nRedirection Operators:")
    print("  >     Overwrite destination file with output")
    print("  >>    Append output to the end of destination file")
    print("\nExamples:")
    print("  echo Hello World")
    print("  echo -e 'Line 1\\nLine 2'")
    print("  echo 'System log entry' >> log.txt")