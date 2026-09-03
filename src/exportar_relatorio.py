"""Funções para exportação dos resultados do projeto."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def exportar_csv(
    df: pd.DataFrame,
    caminho: str | Path,
) -> Path:
    """Exporta um DataFrame para CSV."""

    arquivo = Path(caminho)
    arquivo.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        arquivo,
        index=False,
        encoding="utf-8-sig",
    )

    return arquivo


def exportar_excel(
    df: pd.DataFrame,
    caminho: str | Path,
) -> Path:
    """Exporta um DataFrame para Excel."""

    arquivo = Path(caminho)
    arquivo.parent.mkdir(parents=True, exist_ok=True)

    df.to_excel(
        arquivo,
        index=False,
    )

    return arquivo
