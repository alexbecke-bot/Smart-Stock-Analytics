import pandas as pd

def resumo_estoque(df):
    return df.groupby("produto").agg(
        estoque_atual=("estoque","last"),
        vendas_totais=("vendas","sum")
    ).reset_index()
