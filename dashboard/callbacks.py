import json
from dash import Output, Input, State, callback, dash_table
import dash
import pandas as pd

# Função utilitária para atualizar o JSON original
# Busca a transação pelo conjunto de chaves únicas e altera a categoria

def update_categoria_in_json(origem_arquivo, row, categoria):
    with open(origem_arquivo, encoding="utf-8") as f:
        data = json.load(f)
    changed = False
    def normaliza_data(data_json, data_row):
        # data_json: formato 'dd/mm' ou 'dd/mm/yyyy'
        # data_row: pode ser '2025-04-07T00:00:00' ou '07/04' etc
        if not data_json or not data_row:
            return False
        # Extrai dia e mês do data_row
        if 'T' in str(data_row):
            # formato ISO
            try:
                from datetime import datetime
                dt = datetime.fromisoformat(str(data_row).split('T')[0])
                dia = f"{dt.day:02d}"
                mes = f"{dt.month:02d}"
                return f"{dia}/{mes}" == str(data_json)[:5]
            except Exception:
                return False
        # Se já está no formato dd/mm
        return str(data_row)[:5] == str(data_json)[:5]

    for cartao in data.get("cartoes", []):
        titular = cartao.get("titular", "")
        numero = cartao.get("numero_mascarado", "")
        for lanc in cartao.get("lancamentos", []):
            tipo = lanc.get("tipo", "")
            # Se houver 'itens', busca dentro
            if "itens" in lanc and isinstance(lanc["itens"], list):
                for item in lanc["itens"]:
                    if (
                        normaliza_data(item.get("data"), row["data"]) and
                        str(item.get("descricao")) == str(row["descricao"]) and
                        str(item.get("valor")) == str(row["valor"])
                    ):
                        item["categoria"] = categoria
                        changed = True
            else:
                if (
                    normaliza_data(lanc.get("data"), row["data"]) and
                    str(lanc.get("descricao")) == str(row["descricao"]) and
                    str(lanc.get("valor")) == str(row["valor"])
                ):
                    lanc["categoria"] = categoria
                    changed = True
    if changed:
        with open(origem_arquivo, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

# Callback para salvar edição da categoria
from dash import ctx

def register_categoria_callback(app):
    @app.callback(
        Output("tabela-transacoes", "data"),
        Input("tabela-transacoes", "data"),
        State("tabela-transacoes", "active_cell"),
    )
    def save_categoria_edit(rows, active_cell):
        if active_cell is None:
            raise dash.exceptions.PreventUpdate
        row_idx = active_cell.get("row")
        col_id = active_cell.get("column_id")
        if col_id != "categoria":
            raise dash.exceptions.PreventUpdate
        row = rows[row_idx]
        print(f"Salvando categoria: {row.get('categoria')} para linha: {row}")
        if "categoria" in row and "_origem_arquivo" in row:
            update_categoria_in_json(row["_origem_arquivo"], row, row["categoria"])
        return rows
