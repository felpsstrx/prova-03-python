import dao.clientes
from erros import RegraNegocio
from servicos.validacao import validar_cpf


def listar(termo=""):
    return dao.clientes.listar(termo)


def validar_cpf_livre(cpf):
    validar_cpf(cpf)
    if dao.clientes.buscar(cpf):
        raise RegraNegocio("Já existe um cliente com esse CPF.")


def cadastrar(cliente):
    validar_cpf_livre(cliente["cpf"])
    dao.clientes.inserir(cliente)
    return dao.clientes.buscar(cliente["cpf"])


def atualizar(cpf, cliente):
    dao.clientes.atualizar(cpf, cliente)


def validar_exclusao(cliente):
    if cliente["compras"] or cliente["test_drives"]:
        raise RegraNegocio("O cliente possui compras ou test-drives e não pode ser excluído.")


def excluir(cliente):
    validar_exclusao(cliente)
    dao.clientes.excluir(cliente["cpf"])
