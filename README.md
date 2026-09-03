# Smart Stock Analytics

Projeto de análise de estoque e demanda desenvolvido em Python, com foco em organização de dados, indicadores de estoque, Curva ABC e visualização interativa.

## Objetivo

O projeto transforma dados de estoque e vendas em informações para apoiar decisões relacionadas a:

- controle de estoque;
- identificação dos produtos com maior valor armazenado;
- análise de entradas e saídas;
- acompanhamento de indicadores (KPIs);
- classificação de produtos pela Curva ABC;
- análise do histórico de vendas;
- visualização dos resultados em um dashboard interativo.

## Tecnologias

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Matplotlib
- Scikit-learn
- OpenPyXL

## Estrutura do projeto

```text
Smart Stock Analytics/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   │   ├── estoque.csv
│   │   ├── estoque.xlsx
│   │   ├── fornecedores.csv
│   │   └── vendas.csv
│   └── processed/
├── notebooks/
├── outputs/
│   ├── charts/
│   └── reports/
├── src/
│   ├── analise_estoque.py
│   ├── carregar_dados.py
│   ├── config.py
│   ├── curva_abc.py
│   ├── exportar_relatorio.py
│   ├── kpis.py
│   ├── limpeza_dados.py
│   ├── previsao_demanda.py
│   └── utils.py
├── tests/
├── .gitignore
├── README.md
└── requirements.txt
