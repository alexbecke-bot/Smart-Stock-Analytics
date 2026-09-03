"""Funções utilitárias compartilhadas pelo projeto."""
from __future__ import annotations
import logging
import re
import unicodedata
from pathlib import Path
from typing import Iterable
import pandas as pd


def configurar_logger(nome: str = "estoque_demanda") -> logging.Logger:
    logger = logging.getLogger(nome)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


def normalizar_nome_coluna(valor: str) -> str:
    texto = unicodedata.normalize("NFKD", str(valor)).encode("ascii", "ignore").decode("ascii")
    texto = re.sub(r"[^a-z0-9]+", "_", texto.strip().lower())
    return texto.strip("_")


def normalizar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    copia = df.copy()
    copia.columns = [normalizar_nome_coluna(c) for c in copia.columns]
    return copia


def validar_colunas(df: pd.DataFrame, colunas_obrigatorias: Iterable[str]) -> None:
    ausentes = [c for c in colunas_obrigatorias if c not in df.columns]
    if ausentes:
        raise ValueError("Colunas obrigatórias ausentes: " + ", ".join(ausentes))


def garantir_diretorio(caminho: Path) -> Path:
    caminho.mkdir(parents=True, exist_ok=True)
    return caminho


def salvar_csv(df: pd.DataFrame, caminho: Path, *, index: bool = False) -> Path:
    garantir_diretorio(caminho.parent)
    df.to_csv(caminho, index=index, encoding="utf-8-sig")
    return caminho
