# page2_cb.py - Callbacks de la page 2
# Commit 4 : Mise en place des callbacks pour la page 2

import pandas as pd
from dash import Input, Output, callback

# ── Chargement des données ─────────────────────────────────────────────────────
df = pd.read_csv("datas/avocado.csv")
df["Date"] = pd.to_datetime(df["Date"])

HIDDEN_COLS = {"Unnamed: 0", "4046", "4225", "4770", "Small Bags", "Large Bags", "XLarge Bags"}
VISIBLE_COLS = [c for c in df.columns if c not in HIDDEN_COLS]


def register_callbacks(app):
    """Enregistre les callbacks de la page 2."""

    @app.callback(
        Output("table-avocado", "data"),
        Output("badge-rows-p2", "children"),
        Input("select-region-p2", "value"),
        Input("radio-type-p2", "value"),
    )
    def update_table(region, avocado_type):
        """
        Filtre le tableau en fonction de la région et du type d'avocat sélectionnés.
        Met à jour le badge avec le nombre de lignes affichées.
        """
        # Filtrage par région
        dff = df[df["region"] == region].copy()

        if avocado_type != "Tous":
            dff = dff[dff["type"] == avocado_type]

        dff = dff[VISIBLE_COLS]

        
        if "Date" in dff.columns:
            dff["Date"] = dff["Date"].dt.strftime("%Y-%m-%dT%H:%M:%S")

        n_rows = len(dff)
        badge_text = f"Lignes: {n_rows}"

        return dff.to_dict("records"), badge_text
