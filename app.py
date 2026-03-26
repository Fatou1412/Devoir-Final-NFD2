# app.py - Fichier principal de l'application Dash
# Commit 6 : Passage à une application multipages
# Auteur : NFD
# Université de TOURS - 2025/2026

import dash
import dash_bootstrap_components as dbc
from dash import dcc, html, Input, Output

# ── Import des layouts ─────────────────────────────────────────────────────────
from pages.page1 import layout as layout_page1
from pages.page2 import layout as layout_page2
from pages.page3 import layout as layout_page3

# ── Import des callbacks ───────────────────────────────────────────────────────
from pages.page1_cb import register_callbacks as register_cb_p1
from pages.page2_cb import register_callbacks as register_cb_p2

# ── Initialisation de l'application ───────────────────────────────────────────
app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800&family=Open+Sans:wght@300;400;600&display=swap",
    ],
    suppress_callback_exceptions=True,  # nécessaire pour les applications multipages
    title="Avocado Dashboard",
    meta_tags=[{"name": "viewport", "content": "width=device-width, initial-scale=1"}],
)

# ── Enregistrement des callbacks ───────────────────────────────────────────────
register_cb_p1(app)
register_cb_p2(app)

# ── Layout principal : barre de navigation + contenu dynamique ────────────────
app.layout = html.Div(
    [
        # Barre de navigation
        dbc.Navbar(
            dbc.Container(
                [
                    # Logo / Titre de l'application
                    dbc.NavbarBrand(
                        [
                            html.Span("Application des ", style={"color": "#ffffff"}),
                            html.Span("M1 MECEN", style={"color": "#E87722"}),
                        ],
                        href="/",
                        className="navbar-brand me-4",
                    ),

                    # Bouton hamburger pour mobile
                    dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),

                    # Liens de navigation
                    dbc.Collapse(
                        dbc.Nav(
                            [
                                dbc.NavItem(
                                    dcc.Link(
                                        "Comparaison entre régions",
                                        href="/",
                                        className="nav-link-custom",
                                        id="link-page1",
                                    )
                                ),
                                dbc.NavItem(
                                    dcc.Link(
                                        "Affichage des données",
                                        href="/page2",
                                        className="nav-link-custom",
                                        id="link-page2",
                                    )
                                ),
                                dbc.NavItem(
                                    dcc.Link(
                                        "Aide en ligne",
                                        href="/page3",
                                        className="nav-link-custom",
                                        id="link-page3",
                                    )
                                ),
                            ],
                            className="ms-auto",
                            navbar=True,
                        ),
                        id="navbar-collapse",
                        is_open=False,
                        navbar=True,
                    ),
                ],
                fluid=True,
            ),
            className="navbar-custom",
            dark=True,
            sticky="top",
        ),

        # Composant de routage
        dcc.Location(id="url", refresh=False),

        # Zone de contenu des pages
        html.Div(id="page-content"),
    ],
    id="app-main-container",
)


# ── Callback de navigation ─────────────────────────────────────────────────────
@app.callback(
    Output("page-content", "children"),
    Input("url", "pathname"),
)
def display_page(pathname):
    """Affiche la page correspondant à l'URL."""
    if pathname == "/page2":
        return layout_page2()
    elif pathname == "/page3":
        return layout_page3()
    else:
        # Par défaut : page 1
        return layout_page1()


# ── Callback highlight lien actif ─────────────────────────────────────────────
@app.callback(
    Output("link-page1", "className"),
    Output("link-page2", "className"),
    Output("link-page3", "className"),
    Input("url", "pathname"),
)
def update_active_link(pathname):
    """Met en évidence le lien de navigation correspondant à la page active."""
    base = "nav-link-custom"
    active = "nav-link-custom active"
    if pathname == "/page2":
        return base, active, base
    elif pathname == "/page3":
        return base, base, active
    else:
        return active, base, base


# ── Callback toggle navbar mobile ─────────────────────────────────────────────
@app.callback(
    Output("navbar-collapse", "is_open"),
    Input("navbar-toggler", "n_clicks"),
    prevent_initial_call=True,
)
def toggle_navbar(n_clicks):
    """Ouvre/ferme la navbar sur mobile."""
    return n_clicks % 2 == 1


# ── Point d'entrée ────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
