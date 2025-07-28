import plotly.express as px

def grafico_gastos_dia(df):
    return px.bar(df, x='data', y='valor', title="Gasto por Dia")

def grafico_por_categoria(df):
    return px.pie(df, names='categoria', values='valor', title='Gasto por Categoria')
