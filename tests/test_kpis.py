import pandas as pd

from src.kpis import calcular_kpis


def test_calcular_kpis():
    df = pd.DataFrame(
        {
            "produto": ["Camiseta", "Calça"],
            "entrada": [120, 80],
            "saida": [85, 55],
            "estoque_atual": [35, 25],
            "preco": [15.90, 39.90],
            "valor_estoque": [556.50, 997.50],
        }
    )

    kpis = calcular_kpis(df)

    assert kpis["produtos"] == 2
    assert kpis["entrada_total"] == 200
    assert kpis["saida_total"] == 140
    assert kpis["estoque_total"] == 60
    assert kpis["valor_total_estoque"] == 1554.00
    assert kpis["preco_medio"] == 27.90
