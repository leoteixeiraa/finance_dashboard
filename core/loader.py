def load_multiple_json_to_df(paths):
    import pandas as pd
    dfs = []
    for path in paths:
        df = load_json_to_df(path)
        dfs.append(df)
    return pd.concat(dfs, ignore_index=True)

import pandas as pd
import json

def load_json_to_df(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    # Descobre o ano da fatura
    ano_fatura = None
    if "fatura_mes" in data:
        mes_ano = data["fatura_mes"].split("/")
        if len(mes_ano) == 2:
            ano_fatura = mes_ano[1]

    rows = []
    for cartao in data.get("cartoes", []):
        titular = cartao.get("titular", "")
        numero = cartao.get("numero_mascarado", "")
        for lanc in cartao.get("lancamentos", []):
            tipo = lanc.get("tipo", "")
            # Se houver 'itens', processa todos
            if "itens" in lanc and isinstance(lanc["itens"], list):
                for item in lanc["itens"]:
                    rows.append({
                        "data": item.get("data"),
                        "descricao": item.get("descricao"),
                        "valor": item.get("valor"),
                        "titular": titular,
                        "cartao": numero,
                        "tipo": tipo,
                        "parcela": item.get("parcela")
                    })
            else:
                # Caso não haja 'itens', processa o próprio lançamento
                rows.append({
                    "data": lanc.get("data"),
                    "descricao": lanc.get("descricao"),
                    "valor": lanc.get("valor"),
                    "titular": titular,
                    "cartao": numero,
                    "tipo": tipo,
                    "parcela": lanc.get("parcela")
                })
    df = pd.DataFrame(rows)

    def parse_data(d):
        if not d:
            return pd.NaT
        if len(d) == 5 and ano_fatura:  # formato "dd/mm"
            return pd.to_datetime(f"{d}/{ano_fatura}", dayfirst=True, errors="coerce")
        return pd.to_datetime(d, dayfirst=True, errors="coerce")
    df["data"] = df["data"].apply(parse_data)
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    return df
