from src.dashboard import carregar_indicadores
import pandas as pd

df=pd.read_csv('data/vendas.csv')
print(carregar_indicadores(df))
