# Application Dash - Analyse des ventes d'avocats

Projet réalisé dans le cadre du cours Dash 2025-2026 - Université de TOURS.

## Prérequis

- Python 3.9+
- [UV](https://github.com/astral-sh/uv) (gestionnaire de paquets Python)

## Installation

### 1. Cloner le dépôt

```bash
git clone <url-du-depot>
cd devoir2NFD
```

### 2. Initialiser l'environnement avec UV

```bash
uv venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate  # Windows
```

### 3. Installer les dépendances

```bash
uv pip install -r requirements.txt
```

## Lancer l'application

```bash
python app.py
```

L'application sera accessible à l'adresse : [http://127.0.0.1:8050](http://127.0.0.1:8050)

## Structure du projet

```
devoir2NFD/
├── app.py                  # Fichier principal (point d'entrée)
├── pages/
│   ├── page1.py            # Layout de la page 1 (comparaison régions)
│   ├── page1_cb.py         # Callbacks de la page 1
│   ├── page2.py            # Layout de la page 2 (tableau de données)
│   ├── page2_cb.py         # Callbacks de la page 2
│   └── page3.py            # Layout de la page 3 (documentation Markdown)
├── assets/
│   ├── style.css           # Styles CSS globaux
│   └── BG.jpg              # Image de fond
├── datas/
│   └── avocado.csv         # Jeu de données
├── requirements.txt        # Dépendances Python
└── README.md               # Ce fichier
```

## Pages

- **Page 1 - Comparaison entre régions** : Graphiques de comparaison des volumes vendus entre régions principales et une région sélectionnable.
- **Page 2 - Affichage des données** : Tableau interactif filtrable par région et type d'avocat.
- **Page 3 - Aide en ligne** : Documentation sur les concepts Dash (Page, Layout, Callback) affichée dans des onglets.

## Données

Le fichier `avocado.csv` contient des données sur les ventes d'avocats aux États-Unis avec les colonnes : Date, AveragePrice, Total Volume, types d'avocats (4046, 4225, 4770), sacs (Total/Small/Large/XLarge Bags), type, year, region.
