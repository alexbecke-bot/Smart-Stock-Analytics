"""Dashboard interativo do Smart Stock Analytics."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st

from src.analise_estoque import (
    produto_maior_estoque,
    produto_maior_valor_estoque,
    resumo_estoque,
)
from src.carregar_dados import carregar_estoque, carregar_vendas
from src.config import ESTOQUE_FILE, VENDAS_FILE
from src.curva_abc import curva_abc
from src.kpis import calcular_kpis
from src.limpeza_dados import limpar_estoque, limpar_vendas
from src.previsao_demanda import prever_demanda


st.set_page_config(
    page_title="Smart Stock Analytics",
    page_icon="📦",
    layout="wide",
)

st.title("📦 Smart Stock Analytics")
st.subheader("Dashboard de análise de estoque e demanda")

# Carregamento e preparação dos dados
estoque = carregar_estoque(ESTOQUE_FILE)
estoque = limpar_estoque(estoque)

vendas = carregar_vendas(VENDAS_FILE)
vendas = limpar_vendas(vendas)

# KPIs
kpis = calcular_kpis(estoque)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Produtos",
    kpis["produtos"],
)

col2.metric(
    "Estoque atual",
    f'{kpis["estoque_total"]} un.',
)

col3.metric(
    "Valor do estoque",
    f'€ {kpis["valor_total_estoque"]:,.2f}',
)

col4.metric(
    "Unidades vendidas",
    int(vendas["quantidade"].sum()),
)

st.divider()

# Resumo do estoque
st.header("Análise do estoque")

resumo = resumo_estoque(estoque)

st.dataframe(
    resumo,
    use_container_width=True,
    hide_index=True,
)

# Destaques
produto_estoque = produto_maior_estoque(estoque)
produto_valor = produto_maior_valor_estoque(estoque)

col1, col2 = st.columns(2)

with col1:
    st.info(
        f'📦 Maior estoque: **{produto_estoque["produto"]}** '
        f'({int(produto_estoque["estoque_atual"])} unidades)'
    )

with col2:
    st.info(
        f'💰 Maior valor em estoque: **{produto_valor["produto"]}** '
        f'(€ {produto_valor["valor_estoque"]:,.2f})'
    )

st.divider()

# Curva ABC
st.header("Curva ABC")

abc = curva_abc(estoque)

st.dataframe(
    abc,
    use_container_width=True,
    hide_index=True,
)

st.divider()

# Demanda
st.header("Análise de demanda")

demanda = prever_demanda(vendas)

st.dataframe(
    demanda,
    use_container_width=True,
    hide_index=True,
)

st.caption(
    "Observação: o dataset atual não possui datas de vendas. "
    "Por isso, a análise de demanda representa o histórico disponível "
    "e não uma previsão temporal semanal ou mensal."
)
