# (Opcional) Classifica ou infere categorias

def categorizar(descricao):
    desc = descricao.upper() if descricao else ""
    if "IFOOD" in desc or "MARMITARIA" in desc:
        return "Alimentação"
    elif "UBER" in desc:
        return "Transporte"
    elif "ESTAPAR" in desc:
        return "Estacionamento"
    elif "PADOCADAPRACA" in desc:
        return "Padaria"
    # Evita falso positivo para MERCADOCAR
    elif ("SUPERMERCADO" in desc or ("MERCADO" in desc and "MERCADOCAR" not in desc)):
        return "Supermercado"
    elif "FARMACIA" in desc or "DROGASIL" in desc:
        return "Farmácia"
    elif "GASOLINA" in desc or "POSTO" in desc or "ABASTEC" in desc:
        return "Combustível"
    elif "ACADEMIA" in desc:
        return "Academia"
    elif "ALUGUEL" in desc:
        return "Moradia"
    elif "INTERNET" in desc:
        return "Internet"
    elif "LUZ" in desc:
        return "Energia"
    elif "CELULAR" in desc:
        return "Celular"
    else:
        return "Outros"
