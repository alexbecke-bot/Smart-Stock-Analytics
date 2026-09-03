"""Configurações centrais do projeto."""

from pathlib import Path

# Diretório raiz do projeto
BASE_DIR = Path(__file__).resolve().parents[1]

# Dados
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

ESTOQUE_FILE = RAW_DATA_DIR / "estoque.csv"
VENDAS_FILE = RAW_DATA_DIR / "vendas.csv"
FORNECEDORES_FILE = RAW_DATA_DIR / "fornecedores.csv"
ESTOQUE_EXCEL_FILE = RAW_DATA_DIR / "estoque.xlsx"

# Saídas
OUTPUT_DIR = BASE_DIR / "outputs"
REPORTS_DIR = OUTPUT_DIR / "reports"
CHARTS_DIR = OUTPUT_DIR / "charts"

# Arquivos processados
ESTOQUE_PROCESSADO_FILE = PROCESSED_DATA_DIR / "estoque_processado.csv"
VENDAS_PROCESSADAS_FILE = PROCESSED_DATA_DIR / "vendas_processadas.csv"

# Colunas principais do estoque
STOCK_ID_COLUMN = "codigo"
PRODUCT_COLUMN = "produto"
ENTRY_COLUMN = "entrada"
EXIT_COLUMN = "saida"
PRICE_COLUMN = "preco"

# Colunas principais das vendas
SALE_ID_COLUMN = "vendaid"
QUANTITY_COLUMN = "quantidade"
VALUE_COLUMN = "valor"

# Colunas dos fornecedores
SUPPLIER_COLUMN = "fornecedor"
CONTACT_COLUMN = "contato"

# Criar diretórios necessários automaticamente
for directory in (
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    REPORTS_DIR,
    CHARTS_DIR,
):
    directory.mkdir(parents=True, exist_ok=True)
