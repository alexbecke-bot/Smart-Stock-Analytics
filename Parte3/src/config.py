"""Configurações centrais do projeto."""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
OUTPUT_DIR = BASE_DIR / "outputs"
REPORTS_DIR = OUTPUT_DIR / "reports"
CHARTS_DIR = OUTPUT_DIR / "charts"

DEFAULT_INPUT_FILE = RAW_DATA_DIR / "vendas_estoque.csv"
CLEAN_DATA_FILE = PROCESSED_DATA_DIR / "dados_limpos.csv"

DATE_COLUMN = "data"
PRODUCT_COLUMN = "produto"
SALES_COLUMN = "vendas"
STOCK_COLUMN = "estoque"
PRICE_COLUMN = "preco_unitario"
REQUIRED_COLUMNS = [DATE_COLUMN, PRODUCT_COLUMN, SALES_COLUMN, STOCK_COLUMN]

for directory in (RAW_DATA_DIR, PROCESSED_DATA_DIR, REPORTS_DIR, CHARTS_DIR):
    directory.mkdir(parents=True, exist_ok=True)
