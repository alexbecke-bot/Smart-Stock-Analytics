"""Cálculo dos principais indicadores do estoque."""

from __future__ import annotations

import pandas as pd


def calcular_kpis(df: pd.DataFrame) -> dict[str, float | int]:
    """Calcula os principais KPIs do estoque."""

    return {
        "produtos": int(df["produto"].nunique()),
        "entrada_total": int(df["entrada"].sum()),
        "saida_total": int(df["saida"].sum()),
        "estoque_total": int(df["estoque_atual"].sum()),
        "valor_total_estoque": round(
            float(df["valor_estoque"].sum()),
            2,
        ),
        "preco_medio": round(
            float(df["preco"].mean()),
            2,
        ),
    }

