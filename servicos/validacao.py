import re
import unicodedata
from datetime import date

from erros import RegraNegocio


def somente_digitos(valor):
    return re.sub(r"\D", "", valor)


def normalizar_placa(valor):
    return re.sub(r"[\s-]", "", valor).upper()


def sem_acentos(valor):
    return unicodedata.normalize("NFKD", valor).encode("ascii", "ignore").decode()


def validar_cpf(cpf):
    if len(cpf) != 11:
        raise RegraNegocio("O CPF deve ter 11 números.")


def validar_chassi(chassi):
    if len(chassi) != 17:
        raise RegraNegocio("O chassi deve ter 17 caracteres.")


def validar_placa(placa):
    if len(placa) != 7:
        raise RegraNegocio("A placa deve ter 7 caracteres.")


def validar_telefone(telefone):
    if not telefone:
        raise RegraNegocio("Digite o telefone usando números.")


def validar_email(email):
    if "@" not in email:
        raise RegraNegocio("E-mail inválido.")


def validar_login(login):
    if " " in login:
        raise RegraNegocio("O usuário não pode ter espaços.")


def idade(nascimento):
    hoje = date.today()
    return hoje.year - nascimento.year - ((hoje.month, hoje.day) < (nascimento.month, nascimento.day))
