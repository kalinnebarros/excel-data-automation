
import pandas as pd

from src.limpeza import (
    limpar_nomes,
    remover_duplicados,
    separar_registros
)


def test_limpar_nomes():
    dados = pd.DataFrame({
        "nome": [" Maria Silva ", " João Santos "]
    })

    resultado = limpar_nomes(dados)

    assert resultado["nome"].tolist() == [
        "Maria Silva",
        "João Santos"
    ]


def test_remover_duplicados():
    dados = pd.DataFrame({
        "nome": ["Maria", "Maria", "João"],
        "email": ["maria@email.com", "maria@email.com", "joao@email.com"],
        "idade": [25, 25, 30]
    })

    resultado, duplicados = remover_duplicados(dados)

    assert len(resultado) == 2
    assert len(duplicados) == 1


def test_separar_registros():
    dados = pd.DataFrame({
        "nome": ["Maria", "João", "Ana"],
        "email": [
            "maria@gmail.com",
            "joao@email",
            "ana@hotmail.com"
        ],
        "idade": [25, 30, 150]
    })

    validos, invalidos = separar_registros(dados)

    assert len(validos) == 1
    assert len(invalidos) == 2
    assert validos.iloc[0]["nome"] == "Maria"
