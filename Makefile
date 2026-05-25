.PHONY: help install dev test run clean lint format

help:
	@echo "RedOS - Commandes disponibles:"
	@echo ""
	@echo "  make install       - Installer les dépendances"
	@echo "  make dev           - Installer en mode développement"
	@echo "  make test          - Lancer les tests"
	@echo "  make run           - Lancer RedOS"
	@echo "  make clean         - Nettoyer les fichiers temporaires"
	@echo "  make format        - Formater le code (optionnel)"
	@echo "  make lint          - Linter le code (optionnel)"

install:
	pip install -r requirements.txt

dev:
	pip install -e .

test:
	python test.py

run:
	python main.py

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name ".DS_Store" -delete
	rm -rf *.egg-info dist build

format:
	@echo "Installation de black..."
	pip install black
	black . --line-length=120

lint:
	@echo "Installation de pylint..."
	pip install pylint
	pylint system_module handlers utils pkg startup || true
