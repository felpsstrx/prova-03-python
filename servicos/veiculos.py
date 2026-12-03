from datetime import date

import dao.veiculos
from erros import RegraNegocio
from servicos.validacao import validar_chassi, validar_placa

SITUACOES = ["novo", "seminovo"]
ANO_MINIMO = 1950


def ano_maximo():
    return date.today().year + 1


def estoque(termo="", filial="", situacao=None, preco_maximo=None):
    return dao.veiculos.estoque(termo, filial, situacao, preco_maximo)


def listar(termo="", apenas_disponiveis=False):
    return dao.veiculos.listar(termo, apenas_disponiveis)


def disponivel(veiculo):
    return veiculo["num_venda"] is None


def validar_chassi_livre(chassi):
    validar_chassi(chassi)
    if dao.veiculos.buscar(chassi):
        raise RegraNegocio("Já existe um veículo com esse chassi.")


def validar_placa_livre(placa, chassi=None):
    validar_placa(placa)
    if dao.veiculos.placa_em_uso(placa, chassi):
        raise RegraNegocio("Essa placa já está cadastrada em outro veículo.")


def validar_dados(veiculo, chassi=None):
    if veiculo["placa"]:
        validar_placa_livre(veiculo["placa"], chassi)
    if not ANO_MINIMO <= veiculo["ano_fabricacao"] <= ano_maximo():
        raise RegraNegocio(f"O ano de fabricação deve estar entre {ANO_MINIMO} e {ano_maximo()}.")
    if veiculo["ano_modelo"] not in (veiculo["ano_fabricacao"], veiculo["ano_fabricacao"] + 1):
        raise RegraNegocio("O ano do modelo deve ser igual ao de fabricação ou o ano seguinte.")


def cadastrar(veiculo):
    validar_chassi_livre(veiculo["chassi"])
    validar_dados(veiculo)
    dao.veiculos.inserir(veiculo)


def atualizar(veiculo, dados):
    if not disponivel(veiculo):
        raise RegraNegocio("Somente veículos em estoque podem ser alterados.")
    validar_dados(dados, veiculo["chassi"])
    dao.veiculos.atualizar(veiculo["chassi"], dados)


def validar_exclusao(veiculo):
    if not disponivel(veiculo):
        raise RegraNegocio("O veículo já foi vendido e não pode ser excluído.")
    if veiculo["test_drives"]:
        raise RegraNegocio("O veículo possui test-drives registrados e não pode ser excluído.")


def excluir(veiculo):
    validar_exclusao(veiculo)
    dao.veiculos.excluir(veiculo["chassi"])
