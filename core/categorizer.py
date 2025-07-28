# (Opcional) Classifica ou infere categorias

def categorizar_despesa(descricao):
    # Exemplo simples
    if 'supermercado' in descricao.lower():
        return 'Alimentação'
    return 'Outros'
