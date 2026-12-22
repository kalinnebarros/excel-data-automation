
import re


def validar_email(email):
    """
    Verifica se um endereço de e-mail possui formato válido.
    """

    if not isinstance(email, str):
        return False

    padrao = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    return bool(re.match(padrao, email.strip()))


def validar_idade(idade):
    """
    Verifica se a idade é um número válido entre 0 e 120.
    """

    try:
        idade = int(idade)
        return 0 <= idade <= 120

    except (ValueError, TypeError):
        return False
