# page2.py - Layout de la page 2
# Commit 3 : Création du layout de la page 2
# Tableau interactif filtrable par région et type d'avocat

import pandas as pd
import dash_bootstrap_components as dbc
from dash import dcc, html, dash_table

df = pd.read_csv("datas/avocado.csv")
df["Date"] = pd.to_datetime(df["Date"])


ALL_REGIONS = sorted(df["region"].unique().tolist())

ALL_TYPES = sorted(df["type"].unique().tolist())

HIDDEN_COLS = {"Unnamed: 0", "4046", "4225", "4770", "Small Bags", "Large Bags", "XLarge Bags"}

VISIBLE_COLS = [c for c in df.columns if c not in HIDDEN_COLS]


def layout():
    """Retourne le layout complet de la page 2."""
    return dbc.Container(
        [
            # ── Ligne filtres ─────────────────────────────────────────────────
            dbc.Row(
                [
                    # Dropdown région
                    dbc.Col(
                        [
                            html.Label(
                                "Sélectionner une région:",
                                className="fw-semibold mb-1",
                                style={"fontSize": "0.85rem", "color": "#1a1a2e"},
                            ),
                            dcc.Dropdown(
                                id="select-region-p2",
                                options=[{"label": r, "value": r} for r in ALL_REGIONS],
                                value=ALL_REGIONS[0],
                                clearable=False,
                                className="select-custom",
                            ),
                        ],
                        xs=12, sm=12, md=5, lg=4,
                        className="mb-3",
                    ),

                    dbc.Col(
                        [
                            html.Label(
                                "Sélectionner un type:",
                                className="fw-semibold mb-1",
                                style={"fontSize": "0.85rem", "color": "#1a1a2e"},
                            ),
                            dbc.RadioItems(
                                id="radio-type-p2",
                                options=[
                                    {"label": " Tous", "value": "Tous"},
                                    *[
                                        {"label": f" {t}", "value": t}
                                        for t in ALL_TYPES
                                    ],
                                ],
                                value="Tous",
                                inline=True,
                                className="radio-custom",
                                inputClassName="me-1",
                            ),
                        ],
                        xs=12, sm=12, md=5, lg=6,
                        className="mb-3 d-flex flex-column justify-content-start",
                    ),

                    # Badge nombre de lignes
                    dbc.Col(
                        html.Div(
                            dbc.Badge(
                                id="badge-rows-p2",
                                color="warning",
                                className="badge-custom",
                                pill=True,
                            ),
                            className="d-flex align-items-center justify-content-end h-100 pt-3",
                        ),
                        xs=12, sm=12, md=2, lg=2,
                        className="mb-3",
                    ),
                ],
                className="g-2 align-items-end mb-2 px-1",
            ),

            # ── Tableau de données ────────────────────────────────────────────
            dbc.Card(
                dbc.CardBody(
                    dash_table.DataTable(
                        id="table-avocado",
                        columns=[
                            {"name": c, "id": c}
                            for c in VISIBLE_COLS
                        ],
                        data=[],
                        sort_action="native",          # tris natifs sur toutes colonnes
                        page_size=15,
                        style_table={"overflowX": "auto"},
                        style_header={
                            "backgroundColor": "#16213e",
                            "color": "#ffffff",
                            "fontFamily": "Montserrat, sans-serif",
                            "fontWeight": "700",
                            "fontSize": "0.82rem",
                            "letterSpacing": "0.04em",
                            "borderBottom": "2px solid #E87722",
                            "textAlign": "left",
                            "padding": "10px 12px",
                        },
                        style_cell={
                            "fontFamily": "Open Sans, sans-serif",
                            "fontSize": "0.83rem",
                            "padding": "8px 12px",
                            "borderColor": "#e9ecef",
                            "textAlign": "left",
                            "whiteSpace": "normal",
                            "color": "#1a1a2e",
                        },
                        style_data_conditional=[
                            {
                                "if": {"row_index": "odd"},
                                "backgroundColor": "#f7f9fb",
                            },
                            {
                                "if": {"state": "selected"},
                                "backgroundColor": "rgba(232,119,34,0.12)",
                                "border": "1px solid #E87722",
                            },
                        ],
                        style_as_list_view=True,
                    ),
                    className="p-0",
                ),
                className="card-custom",
            ),
        ],
        fluid=True,
        className="page-wrapper",
        id="page2-container",
    )
