# page3.py - Layout de la page 3
# Commit 5 : Création du layout de la page 3
# Affichage des fichiers Markdown dans un composant Tabs

import dash_bootstrap_components as dbc
from dash import dcc, html
import os


def _read_md(filename):
    """Lit le contenu d'un fichier Markdown depuis le dossier racine."""
    path = os.path.join(os.path.dirname(__file__), "..", filename)
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"*Fichier `{filename}` introuvable.*"


def layout():
    """Retourne le layout complet de la page 3."""

    content1 = _read_md("expli1.md")
    content2 = _read_md("expli2.md")
    content3 = _read_md("expli3.md")

    return dbc.Container(
        [
            dbc.Card(
                [
                    # Header de la carte
                    dbc.CardHeader(
                        html.H4(
                            "Présentation de Dash",
                            className="card-title mb-0",
                        ),
                        className="card-header-custom",
                    ),

                    dbc.CardBody(
                        dbc.Tabs(
                            [
                                # ── Onglet 1 : Page ──────────────────────────
                                dbc.Tab(
                                    dcc.Markdown(
                                        content1,
                                        className="markdown-body pt-3",
                                        style={"lineHeight": "1.7"},
                                    ),
                                    label="Accueil",
                                    tab_id="tab-1",
                                    activeTabClassName="fw-bold",
                                ),

                                # ── Onglet 2 : Layout ────────────────────────
                                dbc.Tab(
                                    dcc.Markdown(
                                        content2,
                                        className="markdown-body pt-3",
                                        style={"lineHeight": "1.7"},
                                    ),
                                    label="Layout",
                                    tab_id="tab-2",
                                    activeTabClassName="fw-bold",
                                ),

                                # ── Onglet 3 : CallBack ──────────────────────
                                dbc.Tab(
                                    dcc.Markdown(
                                        content3,
                                        className="markdown-body pt-3",
                                        style={"lineHeight": "1.7"},
                                    ),
                                    label="CallBack",
                                    tab_id="tab-3",
                                    activeTabClassName="fw-bold",
                                ),
                            ],
                            id="tabs-page3",
                            active_tab="tab-1",
                            className="mt-1",
                        ),
                        className="card-body-custom",
                    ),
                ],
                className="card-custom",
            ),
        ],
        fluid=True,
        className="page-wrapper",
        id="page3-container",
    )
