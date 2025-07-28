from dash import html, dcc
from core.loader import load_json_to_df
from config import DATA_PATH
from core.analyzer import gasto_por_dia, por_categoria
from dashboard.charts import grafico_gastos_dia, grafico_por_categoria

def create_layout():
    df = load_json_to_df(DATA_PATH)
    df_dia = gasto_por_dia(df)
    df_cat = por_categoria(df)

    return html.Div([
        html.H1("Dashboard Financeiro Pessoal"),
        html.H3("Gráficos de Gastos"),
        dcc.Graph(figure=grafico_gastos_dia(df_dia)),
        dcc.Graph(figure=grafico_por_categoria(df_cat))
    ])
