
import logging
import pandas as pd

from src.configuracao_log import configurar_log

from src.limpeza import (
    limpar_nomes,
    remover_duplicados,
    separar_registros
)

from src.relatorio import (
    exportar_planilha,
    gerar_resumo
)


logger = configurar_log()


def carregar_planilha(caminho):
    try:
        dados = pd.read_excel(caminho)

        print("Planilha carregada com sucesso!")
        logger.info(f"Planilha carregada: {len(dados)} registros")

        return dados

    except FileNotFoundError:
        logger.exception("Erro: arquivo de entrada nao encontrado")
        print("Erro: arquivo não encontrado.")
        return None

    except Exception:
        logger.exception("Erro inesperado ao carregar a planilha")
        print("Erro ao carregar a planilha.")
        return None


def executar_automacao():

    logger.info("Iniciando automacao de planilhas")

    try:
        caminho = "data/entrada/clientes.xlsx"

        dados = carregar_planilha(caminho)

        if dados is None:
            return

        total_inicial = len(dados)

        # 1. Limpar nomes
        dados = limpar_nomes(dados)

        logger.info("Limpeza dos nomes concluida")

        # 2. Remover duplicidades
        dados, duplicados = remover_duplicados(dados)

        logger.info(f"Duplicidades encontradas: {len(duplicados)}")

        # 3. Validar registros
        validos, invalidos = separar_registros(dados)

        logger.info(f"Registros validos: {len(validos)}")
        logger.info(f"Registros invalidos: {len(invalidos)}")

        # 4. Exportar resultados
        exportar_planilha(validos, "clientes_tratados.xlsx")
        logger.info("Planilha de clientes validos exportada")

        exportar_planilha(invalidos, "clientes_invalidos.xlsx")
        logger.info("Planilha de clientes invalidos exportada")

        exportar_planilha(duplicados, "clientes_duplicados.xlsx")
        logger.info("Planilha de duplicados exportada")

        # 5. Gerar resumo
        resumo = gerar_resumo(
            total_inicial,
            len(duplicados),
            len(validos),
            len(invalidos)
        )

        logger.info("Resumo do processamento gerado")

        print("\n===== RELATORIO DO PROCESSAMENTO =====")
        print(resumo.to_string(index=False))

        print("\nAutomacao finalizada com sucesso!")

        logger.info("Automacao finalizada com sucesso")

    except Exception:
        logger.exception("Erro inesperado durante a automacao")
        print("Ocorreu um erro durante a automacao. Consulte o arquivo de log.")


if __name__ == "__main__":
    executar_automacao()
