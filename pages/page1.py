# page1.py - Layout de la page 1
# Commit 1 : Création du layout de la page 1
# Comparaison entre les quantités vendues pour une région et les totaux généraux

import pandas as pd
import dash_bootstrap_components as dbc
from dash import dcc, html

# ── Chargement des données ─────────────────────────────────────────────────────
df = pd.read_csv("datas/avocado.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Liste des régions disponibles pour le select (triées, sans doublons)
ALL_REGIONS = sorted(df["region"].unique().tolist())

# Régions fixes du premier graphique
FIXED_REGIONS = ["MidSouth", "Northeast", "SouthCentral", "Southeast", "TotalUS", "West"]


def layout():
    """Retourne le layout complet de la page 1."""
    return dbc.Container(
        [
            # ── Carte principale ──────────────────────────────────────────────
            dbc.Card(
                [
                    # Header de la carte
                    dbc.CardHeader(
                        html.H4(
                            "Quantités vendues (Total Volume)",
                            className="card-title mb-0",
                        ),
                        className="card-header-custom",
                    ),
                    # Body de la carte
                    dbc.CardBody(
                        dbc.Row(
                            [
                                # ── Colonne 1 : graphique régions principales ─
                                dbc.Col(
                                    dcc.Graph(
                                        id="graph-fixed-regions",
                                        style={"height": "420px"},
                                        config={"displayModeBar": False},
                                    ),
                                    xs=12, md=6,
                                ),

                                # ── Colonne 2 : badge + select + graphique région ─
                                dbc.Col(
                                    [
                                        # Badge
                                        html.Div(
                                            html.Span(
                                                "Sélectionnez une région:",
                                                className="badge-region",
                                            ),
                                            className="d-flex justify-content-center mb-2",
                                        ),

                                        # Menu déroulant (select)
                                        dcc.Dropdown(
                                            id="select-region-p1",
                                            options=[
                                                {"label": r, "value": r}
                                                for r in ALL_REGIONS
                                            ],
                                            value=ALL_REGIONS[0],
                                            clearable=False,
                                            className="select-custom mb-3",
                                        ),

                                        # Graphique région sélectionnée
                                        dcc.Graph(
                                            id="graph-selected-region",
                                            style={"height": "360px"},
                                            config={"displayModeBar": False},
                                        ),
                                    ],
                                    xs=12, md=6,
                                ),
                            ],
                            className="g-3",
                        ),
                        className="card-body-custom",
                    ),
                ],
                className="card-custom",
            ),
        ],
        fluid=True,
        className="page-wrapper",
        id="page1-container",
    )
