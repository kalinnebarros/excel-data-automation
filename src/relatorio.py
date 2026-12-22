
from pathlib import Path
import pandas as pd


def exportar_planilha(dados, nome_arquivo):
    """
    Exporta uma tabela para um arquivo Excel.
    """

    pasta_saida = Path("data/saida")
    pasta_saida.mkdir(parents=True, exist_ok=True)

    caminho = pasta_saida / nome_arquivo

    dados.to_excel(caminho, index=False)

    print(f"Arquivo gerado: {caminho}")


def gerar_resumo(total, duplicados, validos, invalidos):
    """
    Gera um resumo estatístico do processamento.
    """

    resumo = pd.DataFrame({
        "Indicador": [
            "Registros recebidos",
            "Duplicidades removidas",
            "Registros válidos",
            "Registros inválidos"
        ],
        "Quantidade": [
            total,
            duplicados,
            validos,
            invalidos
        ]
    })

    exportar_planilha(resumo, "resumo_processamento.xlsx")

    return resumo
