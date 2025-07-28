def resumo_mensal(df):
    return df.groupby(df['data'].dt.to_period("M"))['valor'].sum().reset_index()

def gasto_por_dia(df):
    df_dia = df.groupby('data', as_index=False)['valor'].sum()
    return df_dia

def por_categoria(df):
    return df.groupby('categoria')['valor'].sum().reset_index()
