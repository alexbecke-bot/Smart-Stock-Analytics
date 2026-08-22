"""Limpeza e preparação dos dados."""
from __future__ import annotations
import pandas as pd
try:
    from .config import DATE_COLUMN, PRICE_COLUMN, PRODUCT_COLUMN, SALES_COLUMN, STOCK_COLUMN
    from .utils import configurar_logger
except ImportError:
    from config import DATE_COLUMN, PRICE_COLUMN, PRODUCT_COLUMN, SALES_COLUMN, STOCK_COLUMN
    from utils import configurar_logger

logger = configurar_logger(__name__)


def limpar_textos(df: pd.DataFrame) -> pd.DataFrame:
    copia = df.copy()
    if PRODUCT_COLUMN in copia.columns:
        copia[PRODUCT_COLUMN] = copia[PRODUCT_COLUMN].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
    return copia


def tratar_datas(df: pd.DataFrame) -> pd.DataFrame:
    copia = df.copy()
    if DATE_COLUMN in copia.columns:
        copia[DATE_COLUMN] = pd.to_datetime(copia[DATE_COLUMN], errors="coerce", dayfirst=True)
    return copia


def converter_colunas_numericas(df: pd.DataFrame) -> pd.DataFrame:
    copia = df.copy()
    for coluna in (SALES_COLUMN, STOCK_COLUMN, PRICE_COLUMN):
        if coluna in copia.columns:
            copia[coluna] = pd.to_numeric(copia[coluna], errors="coerce")
    return copia


def preencher_valores_ausentes(df: pd.DataFrame) -> pd.DataFrame:
    copia = df.copy()
    if PRICE_COLUMN in copia.columns:
        mediana = copia[PRICE_COLUMN].median()
        if pd.notna(mediana):
            copia[PRICE_COLUMN] = copia[PRICE_COLUMN].fillna(mediana)
    return copia


def remover_registros_invalidos(df: pd.DataFrame) -> pd.DataFrame:
    copia = df.copy()
    essenciais = [c for c in (DATE_COLUMN, PRODUCT_COLUMN, SALES_COLUMN, STOCK_COLUMN) if c in copia.columns]
    copia = copia.dropna(subset=essenciais).drop_duplicates()
    if SALES_COLUMN in copia.columns:
        copia = copia[copia[SALES_COLUMN] >= 0]
    if STOCK_COLUMN in copia.columns:
        copia = copia[copia[STOCK_COLUMN] >= 0]
    if PRICE_COLUMN in copia.columns:
        copia = copia[copia[PRICE_COLUMN] >= 0]
    return copia


def limpar_dados(df: pd.DataFrame) -> pd.DataFrame:
    logger.info("Iniciando limpeza de %s registros", len(df))
    resultado = (df.pipe(limpar_textos)
                   .pipe(tratar_datas)
                   .pipe(converter_colunas_numericas)
                   .pipe(preencher_valores_ausentes)
                   .pipe(remover_registros_invalidos))
    resultado = resultado.sort_values([DATE_COLUMN, PRODUCT_COLUMN], kind="stable").reset_index(drop=True)
    logger.info("Limpeza concluída: %s registros válidos", len(resultado))
    return resultado
