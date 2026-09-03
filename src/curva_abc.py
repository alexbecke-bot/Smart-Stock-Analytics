"""Classificação dos produtos pela Curva ABC."""

from __future__ import annotations

import pandas as pd


def curva_abc(df: pd.DataFrame) -> pd.DataFrame:
    """Classifica os produtos em A, B ou C pelo valor do estoque."""

    resultado = (
        df.groupby("produto", as_index=False)["valor_estoque"]
        .sum()
        .sort_values("valor_estoque", ascending=False)
        .reset_index(drop=True)
    )

    total = resultado["valor_estoque"].sum()

    if total == 0:
        resultado["percentual_acumulado"] = 0.0
        resultado["classe"] = "C"
        return resultado

    resultado["percentual"] = (
        resultado["valor_estoque"] / total * 100
    )

    resultado["percentual_acumulado"] = (
        resultado["percentual"].cumsum()
    )

    resultado["classe"] = resultado["percentual_acumulado"].apply(
        lambda percentual: (
            "A"
            if percentual <= 80
            else "B"
            if percentual <= 95
            else "C"
        )
    )

    return resultado
