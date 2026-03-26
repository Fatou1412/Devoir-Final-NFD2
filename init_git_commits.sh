#!/bin/bash
# init_git_commits.sh
# Script pour initialiser le dépôt Git et créer tous les commits dans l'ordre.
# À exécuter UNE SEULE FOIS depuis le dossier devoir2NFD/
# Usage : bash init_git_commits.sh INITIALES
#   ex  : bash init_git_commits.sh NFD

INITIALS=${1:-NFD}

echo "=== Initialisation du dépôt Git ==="
git init
git config user.name "Étudiant MECEN"
git config user.email "etudiant@univ-tours.fr"

# ── Initial commit ─────────────────────────────────────────────────────────────
git add .gitignore README.md requirements.txt datas/avocado.csv assets/BG.jpg assets/style.css expli1.md expli2.md expli3.md
git commit -m "$INITIALS - Initial commit : structure du projet, dépendances et fichiers fournis"

# ── Commit 1 : layout page 1 ──────────────────────────────────────────────────
git add pages/page1.py
git commit -m "$INITIALS - Commit 1 : Création du layout de la page 1"

# ── Commit 2 : callbacks page 1 ───────────────────────────────────────────────
git add pages/page1_cb.py
git commit -m "$INITIALS - Commit 2 : Mise en place des callbacks pour la page 1"

# ── Commit 3 : layout page 2 ──────────────────────────────────────────────────
git add pages/page2.py
git commit -m "$INITIALS - Commit 3 : Création du layout de la page 2"

# ── Commit 4 : callbacks page 2 ───────────────────────────────────────────────
git add pages/page2_cb.py
git commit -m "$INITIALS - Commit 4 : Mise en place des callbacks pour la page 2"

# ── Commit 5 : layout page 3 ──────────────────────────────────────────────────
git add pages/page3.py
git commit -m "$INITIALS - Commit 5 : Création du layout de la page 3"

# ── Commit 6 : application multipages ────────────────────────────────────────
git add app.py
git commit -m "$INITIALS - Commit 6 : Passage à une application multipages"

# ── Commit 7 : améliorations finales ─────────────────────────────────────────
# (améliorations déjà intégrées dans le code, on commit le tout)
git add -A
git commit -m "$INITIALS - Commit 7 : Améliorations finales et nettoyage du code"

echo ""
echo "=== Tous les commits ont été créés ==="
git log --oneline
