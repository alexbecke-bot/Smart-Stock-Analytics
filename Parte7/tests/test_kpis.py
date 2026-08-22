from src.kpis import calcular_kpis
import pandas as pd

def test_basico():
 df=pd.DataFrame({'produto':['A'],'vendas':[10],'estoque':[5]})
 assert calcular_kpis(df)['vendas_totais']==10
