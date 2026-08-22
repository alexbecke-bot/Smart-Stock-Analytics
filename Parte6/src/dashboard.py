import pandas as pd

def carregar_indicadores(df):
    return {'vendas':df['vendas'].sum(),'produtos':df['produto'].nunique(),'stock':df['estoque'].sum()}
