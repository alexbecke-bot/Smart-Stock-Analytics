def calcular_kpis(df):
    return {
        "vendas_totais": float(df["vendas"].sum()),
        "stock_total": float(df["estoque"].sum()),
        "produtos": int(df["produto"].nunique())
    }
