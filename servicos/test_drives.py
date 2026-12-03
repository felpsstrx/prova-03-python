from datetime import date, datetime, time, timedelta

import dao.test_drives
from erros import RegraNegocio
from servicos.validacao import idade
from servicos.veiculos import disponivel

ABERTURA = time(8, 0)
ULTIMO_INICIO = time(17, 45)
FECHAMENTO = time(18, 0)
DURACAO_MINIMA = 15
IDADE_MINIMA = 18


def inicio(test_drive):
    return datetime.combine(test_drive["data_test_drive"], test_drive["hora"] or time(0, 0))


def status(test_drive):
    return "agendado" if inicio(test_drive) > datetime.now() else "realizado"


def listar(cpf=None, chassi=None):
    return dao.test_drives.listar(cpf=cpf, chassi=chassi)


def proximos():
    agora = datetime.now()
    return [t for t in dao.test_drives.listar_a_partir_de(date.today()) if inicio(t) > agora]


def validar_cliente(cliente):
    if cliente["data_nascimento"] and idade(cliente["data_nascimento"]) < IDADE_MINIMA:
        raise RegraNegocio(f"O cliente precisa ter pelo menos {IDADE_MINIMA} anos para fazer test-drive.")


def validar_horario(data, hora, duracao):
    comeco = datetime.combine(data, hora)
    minutos_livres = (datetime.combine(data, FECHAMENTO) - comeco) // timedelta(minutes=1)
    if comeco <= datetime.now():
        raise RegraNegocio("Esse horário já passou.")
    if not ABERTURA <= hora <= ULTIMO_INICIO:
        raise RegraNegocio("O test-drive deve começar entre 08:00 e 17:45.")
    if duracao < DURACAO_MINIMA:
        raise RegraNegocio(f"A duração mínima é de {DURACAO_MINIMA} minutos.")
    if duracao > minutos_livres:
        raise RegraNegocio("O test-drive precisa terminar até as 18:00.")


def conflitos(data, hora, duracao, chassi, cpf):
    fim = (datetime.combine(data, hora) + timedelta(minutes=duracao)).time()
    return dao.test_drives.conflitos(data, hora, fim, chassi, cpf)


def agendar(cliente, veiculo, data, hora, duracao):
    validar_cliente(cliente)
    if not disponivel(veiculo):
        raise RegraNegocio("Somente veículos em estoque podem ser usados em test-drive.")
    validar_horario(data, hora, duracao)
    if conflitos(data, hora, duracao, veiculo["chassi"], cliente["cpf"]):
        raise RegraNegocio("Já existe test-drive do veículo ou do cliente nesse horário.")
    return dao.test_drives.agendar({
        "data_test_drive": data,
        "hora": hora,
        "duracao_min": duracao,
        "cpf_cliente": cliente["cpf"],
        "chassi": veiculo["chassi"],
    })


def cancelar(test_drive):
    if inicio(test_drive) <= datetime.now():
        raise RegraNegocio("Somente test-drives que ainda vão acontecer podem ser cancelados.")
    dao.test_drives.excluir(test_drive["cod_test_drive"])
