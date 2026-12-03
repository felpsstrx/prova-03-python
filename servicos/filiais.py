import dao.filiais
from erros import RegraNegocio


def listar():
    return dao.filiais.listar()


def cadastrar(filial):
    dao.filiais.inserir(filial)


def atualizar(cod_filial, filial):
    dao.filiais.atualizar(cod_filial, filial)


def validar_exclusao(filial):
    if filial["veiculos"] or filial["vendedores"]:
        raise RegraNegocio("A filial possui veículos ou vendedores vinculados e não pode ser excluída.")


def excluir(filial):
    validar_exclusao(filial)
    dao.filiais.excluir(filial["cod_filial"])
