# page1_cb.py - Callbacks de la page 1
# Commit 2 : Mise en place des callbacks pour la page 1

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Input, Output, callback

# ── Chargement des données ─────────────────────────────────────────────────────
df = pd.read_csv("datas/avocado.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Régions fixes du graphique 1
FIXED_REGIONS = ["MidSouth", "Northeast", "SouthCentral", "Southeast", "TotalUS", "West"]

# Palette couleurs cohérente avec le thème orange/dark
PALETTE = [
    "#E87722", "#0f3460", "#16213e", "#e94560",
    "#4CAF50", "#1a78c2",
]

# ── Styles communs pour les graphiques ────────────────────────────────────────
GRAPH_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(248,249,250,0.9)",
    font=dict(family="Open Sans, sans-serif", size=11, color="#1a1a2e"),
    margin=dict(l=50, r=20, t=40, b=50),
    legend=dict(
        bgcolor="rgba(255,255,255,0.85)",
        bordercolor="#E87722",
        borderwidth=1,
    ),
    xaxis=dict(
        showgrid=True,
        gridcolor="rgba(0,0,0,0.06)",
        title_font=dict(size=11),
    ),
    yaxis=dict(
        showgrid=True,
        gridcolor="rgba(0,0,0,0.06)",
        title_font=dict(size=11),
    ),
)


def register_callbacks(app):
    """Enregistre les callbacks de la page 1."""

    # ── Callback 1 : graphique régions principales (statique au chargement) ───
    @app.callback(
        Output("graph-fixed-regions", "figure"),
        Input("select-region-p1", "value"),   # déclenché une fois au chargement
    )
    def update_fixed_regions(_value):
        """Affiche en permanence les totaux des 6 régions fixes."""
        df_fixed = (
            df[df["region"].isin(FIXED_REGIONS)]
            .groupby(["Date", "region"], as_index=False)["Total Volume"]
            .sum()
            .sort_values("Date")
        )

        fig = px.line(
            df_fixed,
            x="Date",
            y="Total Volume",
            color="region",
            title="Quantités vendues - Régions principales",
            color_discrete_sequence=PALETTE,
            labels={"Total Volume": "Volume total", "Date": "Date", "region": "Région"},
        )
        fig.update_layout(**GRAPH_LAYOUT)
        fig.update_traces(line=dict(width=1.8))
        return fig

    # ── Callback 2 : graphique région sélectionnée ────────────────────────────
    @app.callback(
        Output("graph-selected-region", "figure"),
        Input("select-region-p1", "value"),
    )
    def update_selected_region(region):
        """Met à jour le graphique selon la région choisie dans le dropdown."""
        df_region = (
            df[df["region"] == region]
            .groupby("Date", as_index=False)["Total Volume"]
            .sum()
            .sort_values("Date")
        )

        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=df_region["Date"],
                y=df_region["Total Volume"],
                mode="lines",
                name=region,
                line=dict(color="#E87722", width=2),
                fill="tozeroy",
                fillcolor="rgba(232,119,34,0.10)",
            )
        )
        fig.update_layout(
            title=f"Quantités vendues - {region}",
            xaxis_title="Date",
            yaxis_title="Volume total",
            showlegend=False,
            **GRAPH_LAYOUT,
        )
        return fig
