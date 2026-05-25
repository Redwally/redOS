# 🔴 RedOS

Un système d'exploitation simulé en Python - Une reproduction d'un véritable terminal Linux/Unix avec commandes classiques.

## 🌟 Caractéristiques

- **Terminal interactif** avec prompt personnalisé
- **Simulation de système de fichiers** avec gestion de répertoires
- **20+ commandes prédéfinies** (cd, ls, cat, echo, rm, etc.)
- **Architecture modulaire** pour ajouter facilement de nouvelles commandes
- **Gestion automatique des dépendances** avec vérification au démarrage
- **Interface épurée** avec animations de démarrage

## 📋 Prérequis

- **Python 3.7+**
- Les dépendances suivantes seront installées automatiquement au démarrage :
  - matplotlib
  - numpy
  - requests
  - asteval
  - ping3

## 🚀 Installation

```bash
# Cloner le repository
git clone https://github.com/redwally/redOS.git
cd redOS

# Lancer RedOS
python main.py
```

Le programme vérifiera automatiquement les dépendances et vous proposera de les installer si nécessaire.

## 📖 Commandes disponibles

| Commande | Description |
|----------|-------------|
| `cd` | Naviguer vers un répertoire |
| `ls` | Lister les fichiers et dossiers |
| `pwd` | Afficher le chemin du répertoire courant |
| `cat` | Afficher le contenu d'un fichier |
| `echo` | Afficher du texte |
| `clear` | Effacer l'écran |
| `date` | Afficher la date actuelle |
| `time` | Afficher l'heure actuelle |
| `rm` | Supprimer un fichier |
| `rmdir` | Supprimer un répertoire |
| `whoami` | Afficher l'utilisateur courant |
| `version` | Afficher la version |
| `calc` | Calculatrice simple |
| `ping` | Tester la connectivité |
| `exit` | Quitter RedOS |
| `help` | Afficher l'aide |

## 🏗️ Structure du projet

```
redOS/
├── main.py              # Point d'entrée
├── state.py             # Gestion de l'état du système
├── handlers/
│   └── commands.py      # Gestionnaire des commandes
├── startup/
│   └── boot.py          # Animation de démarrage
├── system_module/       # Commandes du système
│   ├── cd.py
│   ├── ls.py
│   ├── cat.py
│   ├── echo.py
│   └── ... (autres commandes)
├── utils/
│   ├── info.py          # Informations de version
│   ├── logger.py        # Logging
│   └── clear_screen.py  # Utilitaires d'écran
├── module/              # Dossier pour commandes personnalisées
└── pkg/
    └── checker.py       # Vérification des dépendances
```

## 💻 Exemples d'utilisation

```bash
/ RedOs 1.0 / C:\Users\user >> ls
[DIR] Documents
[DIR] Desktop
      file.txt

/ RedOs 1.0 / C:\Users\user >> cd Documents

/ RedOs 1.0 / C:\Users\user\Documents >> echo "Hello RedOS"
Hello RedOS

/ RedOs 1.0 / C:\Users\user\Documents >> calc 2+2*3
8
```

## 🔧 Ajouter une commande personnalisée

Créez un fichier Python dans le dossier `module/` :

```python
# module/mycommand.py
def run(args):
    print(f"Ma commande avec arguments: {args}")
```

Utilisez-la directement dans RedOS :
```bash
/ RedOs 1.0 / C:\Users\user >> mycommand arg1 arg2
```

## 📝 Ajouter une commande système

Créez un fichier dans `system_module/` en suivant le même pattern que les commandes existantes.

## ⚙️ Configuration

Les versions et informations sont configurables dans `utils/info.py` :

```python
RedOsversion = "1.0"
kernelversion = "1.0"
racinefolder = "redOS"
```

## 🐛 Signalement de bugs

Si vous trouvez des bugs, veuillez ouvrir une issue sur GitHub avec :
- Description du problème
- Commandes utilisées
- Message d'erreur exacte

## 📄 Licence

MIT License - Voir LICENSE pour plus de détails

## 👤 Auteur

Créé avec ❤️ par redwally



---

**Version** : 1.0  
**Dernière mise à jour** : Mai 2026
