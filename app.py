from dash import Dash
from dashboard.layout import create_layout

app = Dash(__name__)
app.title = "Financeiro Pessoal"
app.layout = create_layout()

if __name__ == '__main__':
    app.run(debug=True)
