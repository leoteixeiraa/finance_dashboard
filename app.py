
import dash_bootstrap_components as dbc
from dash import Dash
from dashboard.layout import create_layout


app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Financeiro Pessoal"
app.layout = create_layout()

# Registrar o callback de edição de categoria
from dashboard.callbacks import register_categoria_callback
register_categoria_callback(app)

if __name__ == '__main__':
    app.run(debug=True)
