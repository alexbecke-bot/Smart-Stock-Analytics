"""Carregamento e validação inicial dos dados."""
from __future__ import annotations
from pathlib import Path
import pandas as pd
try:
    from .config import REQUIRED_COLUMNS
    from .utils import configurar_logger, normalizar_colunas, validar_colunas
except ImportError:
    from config import REQUIRED_COLUMNS
    from utils import configurar_logger, normalizar_colunas, validar_colunas

logger = configurar_logger(__name__)


def carregar_csv(caminho: str | Path, *, separador: str = ",", validar_schema: bool = True) -> pd.DataFrame:
    arquivo = Path(caminho)
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")
    logger.info("Carregando dados de %s", arquivo)
    try:
        df = pd.read_csv(arquivo, sep=separador, encoding="utf-8-sig")
    except UnicodeDecodeError:
        df = pd.read_csv(arquivo, sep=separador, encoding="latin-1")
    df = normalizar_colunas(df)
    if validar_schema:
        validar_colunas(df, REQUIRED_COLUMNS)
    logger.info("Arquivo carregado com %s linhas e %s colunas", len(df), len(df.columns))
    return df


def carregar_excel(caminho: str | Path, *, aba: str | int = 0, validar_schema: bool = True) -> pd.DataFrame:
    arquivo = Path(caminho)
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {arquivo}")
    df = normalizar_colunas(pd.read_excel(arquivo, sheet_name=aba))
    if validar_schema:
        validar_colunas(df, REQUIRED_COLUMNS)
    return df


def carregar_dados(caminho: str | Path, *, aba: str | int = 0) -> pd.DataFrame:
    arquivo = Path(caminho)
    if arquivo.suffix.lower() == ".csv":
        return carregar_csv(arquivo)
    if arquivo.suffix.lower() in {".xlsx", ".xls"}:
        return carregar_excel(arquivo, aba=aba)
    raise ValueError(f"Formato não suportado: {arquivo.suffix}. Use CSV, XLSX ou XLS.")
