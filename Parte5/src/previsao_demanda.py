import pandas as pd

def prever_demanda(df, janela=7):
    """
    Previsão simples utilizando a média móvel dos últimos N dias.
    """
    resultados = []

    for produto, grupo in df.groupby("produto"):
        grupo = grupo.sort_values("data")
        media = grupo["vendas"].tail(janela).mean()

        resultados.append({
            "produto": produto,
            "previsao_proxima_semana": round(media, 2)
        })

    return pd.DataFrame(resultados)
