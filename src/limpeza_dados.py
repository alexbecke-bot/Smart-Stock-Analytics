"""Limpeza e preparação dos dados de estoque e vendas."""

from __future__ import annotations

import pandas as pd

from .utils import configurar_logger

logger = configurar_logger(__name__)


def limpar_textos(df: pd.DataFrame) -> pd.DataFrame:
    """Remove espaços extras das colunas de texto."""

    copia = df.copy()

    for coluna in copia.select_dtypes(include=["object", "string"]).columns:
        copia[coluna] = (
            copia[coluna]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

    return copia


def converter_numericos(
    df: pd.DataFrame,
    colunas: list[str],
) -> pd.DataFrame:
    """Converte as colunas indicadas para valores numéricos."""

    copia = df.copy()

    for coluna in colunas:
        if coluna in copia.columns:
            copia[coluna] = pd.to_numeric(
                copia[coluna],
                errors="coerce",
            )

    return copia


def limpar_estoque(df: pd.DataFrame) -> pd.DataFrame:
    """Limpa e valida os dados de estoque."""

    logger.info("Iniciando limpeza do estoque: %s registros", len(df))

    copia = limpar_textos(df)

    copia = converter_numericos(
        copia,
        ["entrada", "saida", "preco"],
    )

    copia = copia.dropna(
        subset=["codigo", "produto", "entrada", "saida", "preco"]
    ).drop_duplicates()

    copia = copia[
        (copia["entrada"] >= 0)
        & (copia["saida"] >= 0)
        & (copia["preco"] >= 0)
        & (copia["saida"] <= copia["entrada"])
    ]

    copia["estoque_atual"] = copia["entrada"] - copia["saida"]
    copia["valor_estoque"] = copia["estoque_atual"] * copia["preco"]

    copia = copia.reset_index(drop=True)

    logger.info(
        "Limpeza do estoque concluída: %s registros válidos",
        len(copia),
    )

    return copia


def limpar_vendas(df: pd.DataFrame) -> pd.DataFrame:
    """Limpa e valida os dados de vendas."""

    logger.info("Iniciando limpeza das vendas: %s registros", len(df))

    copia = limpar_textos(df)

    copia = converter_numericos(
        copia,
        ["vendaid", "quantidade", "valor"],
    )

    copia = copia.dropna(
        subset=["vendaid", "produto", "quantidade", "valor"]
    ).drop_duplicates()

    copia = copia[
        (copia["quantidade"] > 0)
        & (copia["valor"] >= 0)
    ]

    copia = copia.reset_index(drop=True)

    logger.info(
        "Limpeza das vendas concluída: %s registros válidos",
        len(copia),
    )

    return copia


def limpar_dados(
    df: pd.DataFrame,
    tipo: str = "estoque",
) -> pd.DataFrame:
    """Função principal de limpeza.

    Parâmetros
    ----------
    df:
        DataFrame que será limpo.
    tipo:
        Tipo de dado: ``estoque`` ou ``vendas``.
    """

    if tipo == "estoque":
        return limpar_estoque(df)

    if tipo == "vendas":
        return limpar_vendas(df)

    raise ValueError(
        "Tipo inválido. Use 'estoque' ou 'vendas'."
    )
