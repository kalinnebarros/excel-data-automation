
import pandas as pd
from src.validacao import validar_email, validar_idade


def limpar_nomes(dados):
    """
    Remove espaços desnecessários dos nomes.
    """

    dados["nome"] = dados["nome"].str.strip()

    return dados


def remover_duplicados(dados):
    """
    Identifica e remove registros duplicados.
    """

    duplicados = dados[dados.duplicated(
        subset=["nome", "email", "idade"],
        keep="first"
    )].copy()

    dados_limpos = dados.drop_duplicates(
        subset=["nome", "email", "idade"],
        keep="first"
    ).copy()

    return dados_limpos, duplicados


def separar_registros(dados):
    """
    Separa registros válidos dos inválidos.
    """

    dados = dados.copy()

    dados["email_valido"] = dados["email"].apply(validar_email)
    dados["idade_valida"] = dados["idade"].apply(validar_idade)

    validos = dados[
        dados["email_valido"] & dados["idade_valida"]
    ].copy()

    invalidos = dados[
        ~(dados["email_valido"] & dados["idade_valida"])
    ].copy()

    return validos, invalidos
