# Guide de contribution

Merci de votre intérêt pour RedOS ! Voici comment vous pouvez contribuer.

## Comment signaler un bug

1. Vérifiez que le bug n'a pas déjà été signalé
2. Décrivez clairement le problème
3. Incluez les étapes pour reproduire le bug
4. Mentionnez votre version de Python et du système d'exploitation

## Comment proposer une amélioration

1. Ouvrez une issue pour discuter votre idée
2. Décrivez clairement l'amélioration proposée
3. Expliquez pourquoi cette amélioration serait utile

## Comment ajouter une commande

### Commande système (dans `system_module/`)

```python
# system_module/mycommand.py

def run(args):
    """Exécute la commande avec les arguments fournis"""
    if not args:
        print("Usage: mycommand <arg1> <arg2>")
        return
    
    # Votre logique ici
    print(f"Commande exécutée avec: {args}")

def help():
    """Affiche l'aide de la commande"""
    print("mycommand: Description courte")
    print("Usage: mycommand <arg1> <arg2>")
```

### Commande externe (dans `module/`)

Même structure que les commandes système, mais placées dans le dossier `module/`.

## Processus de contribution

1. Fork le repository
2. Créez une branche pour votre feature (`git checkout -b feature/amazing-feature`)
3. Commit vos changements (`git commit -m 'Add amazing feature'`)
4. Push vers la branche (`git push origin feature/amazing-feature`)
5. Ouvrez une Pull Request

## Standards de code

- Respectez le style PEP 8
- Documentez vos fonctions
- Testez vos modifications avant de soumettre
- Incluez des messages de commit clairs

## Questions ?

N'hésitez pas à ouvrir une issue pour toute question !
