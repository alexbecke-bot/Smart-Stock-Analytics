"""Funções para carregamento e validação dos dados do projeto."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from .utils import configurar_logger, normalizar_colunas, validar_colunas

logger = configurar_logger(__name__)


def carregar_csv(
    caminho: str | Path,
    *,
    separador: str = ",",
) -> pd.DataFrame:
    """Carrega um arquivo CSV e normaliza seus nomes de colunas."""

    arquivo = Path(caminho)

    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")

    logger.info("Carregando CSV: %s", arquivo)

    try:
        df = pd.read_csv(
            arquivo,
            sep=separador,
            encoding="utf-8-sig",
        )
    except UnicodeDecodeError:
        df = pd.read_csv(
            arquivo,
            sep=separador,
            encoding="latin-1",
        )

    df = normalizar_colunas(df)

    logger.info(
        "CSV carregado: %s linhas e %s colunas",
        len(df),
        len(df.columns),
    )

    return df


def carregar_excel(
    caminho: str | Path,
    *,
    aba: str | int = 0,
) -> pd.DataFrame:
    """Carrega uma planilha Excel e normaliza seus nomes de colunas."""

    arquivo = Path(caminho)

    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")

    logger.info("Carregando Excel: %s", arquivo)

    df = pd.read_excel(
        arquivo,
        sheet_name=aba,
    )

    df = normalizar_colunas(df)

    logger.info(
        "Excel carregado: %s linhas e %s colunas",
        len(df),
        len(df.columns),
    )

    return df


def validar_dados(
    df: pd.DataFrame,
    colunas_obrigatorias: list[str],
) -> pd.DataFrame:
    """Valida se o DataFrame possui as colunas necessárias."""

    validar_colunas(df, colunas_obrigatorias)

    return df


def carregar_estoque(caminho: str | Path) -> pd.DataFrame:
    """Carrega e valida os dados de estoque."""

    df = carregar_csv(caminho)

    return validar_dados(
        df,
        ["codigo", "produto", "entrada", "saida", "preco"],
    )


def carregar_vendas(caminho: str | Path) -> pd.DataFrame:
    """Carrega e valida os dados de vendas."""

    df = carregar_csv(caminho)

    return validar_dados(
        df,
        ["vendaid", "produto", "quantidade", "valor"],
    )


def carregar_fornecedores(caminho: str | Path) -> pd.DataFrame:
    """Carrega e valida os dados de fornecedores."""

    df = carregar_csv(caminho)

    return validar_dados(
        df,
        ["fornecedor", "contato"],
    )


def carregar_estoque_excel(
    caminho: str | Path,
    *,
    aba: str | int = 0,
) -> pd.DataFrame:
    """Carrega e valida o estoque a partir de Excel."""

    df = carregar_excel(caminho, aba=aba)

    return validar_dados(
        df,
        ["codigo", "produto", "entrada", "saida", "preco"],
    )
