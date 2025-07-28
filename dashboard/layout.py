import dash_bootstrap_components as dbc
from dash import html, dcc, dash_table
from core.loader import load_json_to_df
from config import DATA_PATH
from core.analyzer import calcular_kpis, gasto_por_dia, por_categoria, maiores_gastos
from core.categorizer import categorizar
import plotly.express as px


import json

def create_layout():
    # Lê o mês da fatura diretamente do JSON
    with open(DATA_PATH, encoding="utf-8") as f:
        fatura_json = json.load(f)
    fatura_mes = fatura_json.get("fatura_mes", "")

    df = load_json_to_df(DATA_PATH)
    df["categoria"] = df["descricao"].apply(categorizar)

    # KPIs
    kpis = calcular_kpis(df)
    cards = dbc.Row([
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Total Fatura", className="card-title"),
                html.H4(f"R$ {kpis['total_fatura']:.2f}", className="card-text")
            ])
        ], color="primary", inverse=True), md=2),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Total Pago", className="card-title"),
                html.H4(f"R$ {kpis['total_pago']:.2f}", className="card-text")
            ])
        ], color="success", inverse=True), md=2),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Saldo Restante", className="card-title"),
                html.H4(f"R$ {kpis['saldo_restante']:.2f}", className="card-text")
            ])
        ], color="warning", inverse=True), md=2),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Gasto Médio Diário", className="card-title"),
                html.H4(f"R$ {kpis['gasto_medio_dia']:.2f}", className="card-text")
            ])
        ], color="info", inverse=True), md=2),
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H6("Dia de Maior Gasto", className="card-title"),
                html.H4(kpis['dia_maior_gasto'] or "-", className="card-text")
            ])
        ], color="danger", inverse=True), md=2),
    ], className="mb-4")

    # Gráficos
    df_dia = gasto_por_dia(df)
    fig_dia = px.bar(df_dia, x="data", y="valor", title="Gasto por Dia", labels={"data": "Data", "valor": "Valor (R$)"})
    df_cat = por_categoria(df)
    fig_cat = px.pie(df_cat, names="categoria", values="valor", title="Gasto por Categoria")

    # Tabela de todas as transações
    table = dash_table.DataTable(
        data=df.to_dict('records'),
        columns=[{"name": i.capitalize(), "id": i} for i in df.columns],
        style_table={'overflowX': 'auto'},
        style_cell={'textAlign': 'left'},
        page_size=20
    )

    return dbc.Container([
        html.H1(f"Fatura de {fatura_mes}", className="mb-4 mt-2"),
        cards,
        dbc.Row([
            dbc.Col(dcc.Graph(figure=fig_dia), md=6),
            dbc.Col(dcc.Graph(figure=fig_cat), md=6),
        ], className="mb-4"),
        html.H3("Transações Detalhadas", className="mb-3"),
        table
    ], fluid=True)
