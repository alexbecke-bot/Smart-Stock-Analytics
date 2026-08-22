import streamlit as st
import pandas as pd
st.title('Dashboard de Estoque e Demanda')
upload=st.file_uploader('CSV')
if upload:
 df=pd.read_csv(upload)
 st.dataframe(df.head())
 st.metric('Vendas',int(df['vendas'].sum()))
 st.metric('Produtos',df['produto'].nunique())
