
from src.validacao import validar_email, validar_idade


def test_email_valido():
    assert validar_email("maria@email.com") is True


def test_email_invalido():
    assert validar_email("maria@email") is False


def test_idade_valida():
    assert validar_idade(25) is True


def test_idade_invalida():
    assert validar_idade(150) is False


def test_idade_texto():
    assert validar_idade("abc") is False
