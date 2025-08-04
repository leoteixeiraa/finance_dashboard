
import dash_bootstrap_components as dbc
from dash import html, dcc, dash_table, Input, Output, State, callback
from core.loader import load_multiple_json_to_df
from config import DATA_PATHS
from core.analyzer import calcular_kpis, gasto_por_dia, por_categoria, maiores_gastos
from core.categorizer import categorizar
import plotly.express as px
import pandas as pd
import json

def create_layout():
    # Lê todos os meses das faturas
    faturas_mes = []
    for path in DATA_PATHS:
        with open(path, encoding="utf-8") as f:
            fatura_json = json.load(f)
            faturas_mes.append(fatura_json.get("fatura_mes", ""))

    # Adiciona coluna de origem para rastrear de qual arquivo veio cada linha
    dfs = []
    for path in DATA_PATHS:
        df_temp = load_multiple_json_to_df([path])
        df_temp["_origem_arquivo"] = path
        dfs.append(df_temp)
    df = pd.concat(dfs, ignore_index=True)
    print("TITULARES CARREGADOS:", df["titular"].unique())
    print("SHAPE DO DATAFRAME:", df.shape)
    if "categoria" not in df.columns:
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
    # Permite edição apenas da coluna Categoria
    columns = []
    for col in df.columns:
        if col == "categoria":
            columns.append({"name": col.capitalize(), "id": col, "editable": True, "hideable": True})
        else:
            columns.append({"name": col.capitalize(), "id": col, "hideable": True})

    dropdown = dcc.Dropdown(
        id="colunas-dropdown",
        options=[{"label": col.capitalize(), "value": col} for col in df.columns if col != "categoria"],
        multi=True,
        placeholder="Selecione colunas para ocultar"
    )

    table = dash_table.DataTable(
        id="tabela-transacoes",
        data=df.to_dict('records'),
        columns=columns,
        editable=True,
        style_table={'overflowX': 'auto'},
        style_cell={
            'textAlign': 'left',
            'minWidth': '60px',
            'width': 'auto',
            'maxWidth': '300px',
            'whiteSpace': 'normal',
        },
        style_data_conditional=[
            {
                'if': {'column_id': col},
                'width': '80px'
            } for col in df.columns if col in ['data', 'valor', 'parcela']
        ] + [
            {
                'if': {'column_id': 'descricao'},
                'width': '200px'
            },
            {
                'if': {'column_id': 'categoria'},
                'width': '120px'
            },
        ],
        page_size=20
    )

    meses_str = ", ".join(sorted(set(faturas_mes)))
    return dbc.Container([
        html.H1(f"Fatura(s) de {meses_str}", className="mb-4 mt-2"),
        cards,
        dbc.Row([
            dbc.Col(dcc.Graph(figure=fig_dia), md=6),
            dbc.Col(dcc.Graph(figure=fig_cat), md=6),
        ], className="mb-4"),
        html.H3("Transações Detalhadas", className="mb-3"),
        html.Div([
            html.Label("Ocultar colunas:"),
            dropdown
        ], style={"marginBottom": 10, "maxWidth": 400}),
        table
    ], fluid=True)


# O callback para ocultar/exibir colunas deve ser registrado no app.py, após a criação do app.
# Copie o seguinte código para o seu app.py:
#
# from dash import Output, Input, State
# @app.callback(
#     Output("tabela-transacoes", "columns"),
#     Input("colunas-dropdown", "value"),
#     State("tabela-transacoes", "columns"),
# )
# def update_columns(hidden_cols, columns):
#     if not hidden_cols:
#         for col in columns:
#             col["hidden"] = False
#         return columns
#     for col in columns:
#         if col["id"] in hidden_cols:
#             col["hidden"] = True
#         else:
#             col["hidden"] = False
#     return columns
