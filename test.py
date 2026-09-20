#!/usr/bin/env python3
"""
Script de test basique pour RedOS
Vérifie la validité syntaxique de tous les modules
"""

import os
import sys
import py_compile
from pathlib import Path

def test_syntax():
    """Vérifie la syntaxe Python de tous les fichiers"""
    errors = []
    python_files = Path(".").rglob("*.py")
    
    for file in python_files:
        # Ignorer les fichiers __pycache__
        if "__pycache__" in str(file):
            continue
        
        try:
            py_compile.compile(str(file), doraise=True)
            print(f"✓ {file}")
        except py_compile.PyCompileError as e:
            print(f"✗ {file}: {e}")
            errors.append((file, e))
    
    return errors

def test_imports():
    """Vérifie que les imports principaux fonctionnent"""
    errors = []
    try:
        import handlers.commands
        print("✓ handlers.commands")
    except Exception as e:
        print(f"✗ handlers.commands: {e}")
        errors.append(("handlers.commands", e))
    
    try:
        import system_command
        print("✓ system_module")
    except Exception as e:
        print(f"✗ system_module: {e}")
        errors.append(("system_module", e))
    
    try:
        import pkg.checker
        print("✓ pkg.checker")
    except Exception as e:
        print(f"✗ pkg.checker: {e}")
        errors.append(("pkg.checker", e))
    
    return errors

def main():
    """Exécute tous les tests"""
    print("=" * 50)
    print("RedOS - Tests de validité")
    print("=" * 50)
    print()
    
    print("Test 1: Syntaxe Python")
    print("-" * 50)
    syntax_errors = test_syntax()
    print()
    
    print("Test 2: Imports")
    print("-" * 50)
    import_errors = test_imports()
    print()
    
    print("=" * 50)
    total_errors = len(syntax_errors) + len(import_errors)
    if total_errors == 0:
        print("✓ Tous les tests sont passés!")
        return 0
    else:
        print(f"✗ {total_errors} erreur(s) trouvée(s)")
        return 1

if __name__ == "__main__":
    sys.exit(main())
