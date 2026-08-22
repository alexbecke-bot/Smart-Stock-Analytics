import pandas as pd

def curva_abc(df):
    vendas=df.groupby("produto")["vendas"].sum().sort_values(ascending=False)
    pct=(vendas/vendas.sum()).cumsum()
    classes=pct.apply(lambda x:"A" if x<=0.8 else "B" if x<=0.95 else "C")
    return pd.DataFrame({"vendas":vendas,"classe":classes})
