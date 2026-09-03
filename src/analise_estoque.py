"""Análises relacionadas ao estoque."""

from __future__ import annotations

import pandas as pd


def resumo_estoque(df: pd.DataFrame) -> pd.DataFrame:
    """Gera um resumo do estoque por produto."""

    colunas = [
        "codigo",
        "produto",
        "entrada",
        "saida",
        "preco",
        "estoque_atual",
        "valor_estoque",
    ]

    dados = df[colunas].copy()

    return dados.sort_values(
        by="valor_estoque",
        ascending=False,
    ).reset_index(drop=True)


def produto_maior_estoque(df: pd.DataFrame) -> pd.Series:
    """Retorna o produto com maior quantidade em estoque."""

    indice = df["estoque_atual"].idxmax()

    return df.loc[indice]


def produto_maior_valor_estoque(df: pd.DataFrame) -> pd.Series:
    """Retorna o produto com maior valor financeiro em estoque."""

    indice = df["valor_estoque"].idxmax()

    return df.loc[indice]

