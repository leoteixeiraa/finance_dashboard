
import pandas as pd

def resumo_mensal(df):
    return df.groupby(df['data'].dt.to_period("M"))['valor'].sum().reset_index()

def calcular_kpis(df):
    total_fatura = df[df['tipo'] != 'pagamento']['valor'].sum()
    total_pago = df[df['tipo'] == 'pagamento']['valor'].sum()
    saldo_restante = total_fatura + total_pago  # total_pago é negativo
    gasto_medio_dia = df[df['tipo'] != 'pagamento'].groupby('data')['valor'].sum().mean()
    gastos_por_dia = df[df['tipo'] != 'pagamento'].groupby('data')['valor'].sum()
    if not gastos_por_dia.empty:
        dia_maior_gasto = gastos_por_dia.idxmax().strftime('%d/%m')
    else:
        dia_maior_gasto = None
    mes = df['data'].dt.strftime('%m/%Y').iloc[0] if not df.empty else ''
    return {
        'total_fatura': total_fatura,
        'total_pago': abs(total_pago),
        'saldo_restante': saldo_restante,
        'gasto_medio_dia': gasto_medio_dia,
        'dia_maior_gasto': dia_maior_gasto,
        'mes': mes
    }

def gasto_por_dia(df):
    df_dia = df[df['tipo'] != 'pagamento'].groupby('data', as_index=False)['valor'].sum()
    return df_dia

def por_categoria(df):
    return df[df['tipo'] != 'pagamento'].groupby('categoria')['valor'].sum().reset_index()

def por_titular(df):
    return df[df['tipo'] != 'pagamento'].groupby('titular')['valor'].sum().reset_index()

def por_cartao(df):
    return df[df['tipo'] != 'pagamento'].groupby('cartao')['valor'].sum().reset_index()

def maiores_gastos(df, n=10):
    return df[df['tipo'] != 'pagamento'].sort_values('valor', ascending=False).head(n)
