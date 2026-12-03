import dao.vendedores
from erros import RegraNegocio
from servicos.validacao import validar_cpf


def listar():
    return dao.vendedores.listar()


def buscar(matricula):
    return dao.vendedores.buscar(matricula)


def proxima_matricula():
    return dao.vendedores.proxima_matricula()


def validar_matricula_livre(matricula):
    if dao.vendedores.buscar(matricula):
        raise RegraNegocio("Já existe um vendedor com essa matrícula.")


def validar_cpf_livre(cpf):
    validar_cpf(cpf)
    if dao.vendedores.cpf_em_uso(cpf):
        raise RegraNegocio("Já existe um vendedor com esse CPF.")


def cadastrar(vendedor):
    validar_matricula_livre(vendedor["matricula"])
    validar_cpf_livre(vendedor["cpf"])
    dao.vendedores.inserir(vendedor)


def atualizar(matricula, vendedor):
    dao.vendedores.atualizar(matricula, vendedor)


def validar_exclusao(vendedor):
    if vendedor["vendas"]:
        raise RegraNegocio("O vendedor possui vendas registradas e não pode ser excluído.")


def excluir(vendedor):
    validar_exclusao(vendedor)
    dao.vendedores.excluir(vendedor["matricula"])
