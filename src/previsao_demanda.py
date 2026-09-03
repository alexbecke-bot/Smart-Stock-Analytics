"""Estimativa simples de demanda com base no histórico disponível."""

from __future__ import annotations

import pandas as pd


def prever_demanda(df: pd.DataFrame) -> pd.DataFrame:
    """Calcula uma estimativa de demanda por produto.

    A estimativa é baseada na quantidade total vendida
    registrada no dataset disponível.
    """

    resultado = (
        df.groupby("produto", as_index=False)
        .agg(
            quantidade_vendida=("quantidade", "sum"),
            valor_vendido=("valor", "sum"),
        )
        .sort_values(
            "quantidade_vendida",
            ascending=False,
        )
        .reset_index(drop=True)
    )

    resultado["participacao_vendas"] = (
        resultado["quantidade_vendida"]
        / resultado["quantidade_vendida"].sum()
        * 100
    ).round(2)

    return resultado
