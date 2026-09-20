import os

PROJECT_ROOT = os.path.abspath(os.path.dirname(__file__))
VIRTUAL_FS_ROOT = os.path.join(PROJECT_ROOT, "virtual_fs")

os.makedirs(VIRTUAL_FS_ROOT, exist_ok=True)

current_directory = VIRTUAL_FS_ROOT


def resolve_virtual_path(path):
    if path is None:
        return current_directory

    if path in ("", "."):
        return current_directory

    normalized = str(path).replace("\\", "/")

    if normalized.startswith("/") or normalized.startswith("\\"):
        relative = normalized.lstrip("/\\")
        return os.path.normpath(os.path.join(VIRTUAL_FS_ROOT, relative)) if relative else VIRTUAL_FS_ROOT

    if ":" in normalized and normalized[1:3] == ":/":
        relative = normalized.split(":", 1)[1].lstrip("/\\")
        return os.path.normpath(os.path.join(VIRTUAL_FS_ROOT, relative)) if relative else VIRTUAL_FS_ROOT

    return os.path.normpath(os.path.join(current_directory, path))


def display_path():
    try:
        rel = os.path.relpath(current_directory, VIRTUAL_FS_ROOT)
    except ValueError:
        return "/"

    if rel in (".", ""):
        return "/"

    return "/" + rel.replace(os.sep, "/")
