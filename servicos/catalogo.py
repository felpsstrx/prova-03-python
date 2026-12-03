import dao.marcas
import dao.modelos
from erros import RegraNegocio

CATEGORIAS = ["Hatch", "Sedan", "SUV", "Picape", "Utilitário"]
COMBUSTIVEIS = ["Flex", "Gasolina", "Etanol", "Diesel", "Híbrido", "Elétrico"]


def listar_marcas():
    return dao.marcas.listar()


def validar_nome_marca(nome, cod_marca=None):
    existente = dao.marcas.buscar_por_nome(nome)
    if existente and existente["cod_marca"] != cod_marca:
        raise RegraNegocio("Já existe uma marca com esse nome.")


def cadastrar_marca(marca):
    validar_nome_marca(marca["nome"])
    dao.marcas.inserir(marca)


def atualizar_marca(cod_marca, marca):
    validar_nome_marca(marca["nome"], cod_marca)
    dao.marcas.atualizar(cod_marca, marca)


def validar_exclusao_marca(marca):
    if marca["modelos"]:
        raise RegraNegocio("A marca possui modelos cadastrados e não pode ser excluída.")


def excluir_marca(marca):
    validar_exclusao_marca(marca)
    dao.marcas.excluir(marca["cod_marca"])


def listar_modelos():
    return dao.modelos.listar()


def cadastrar_modelo(modelo):
    dao.modelos.inserir(modelo)


def atualizar_modelo(cod_modelo, modelo):
    dao.modelos.atualizar(cod_modelo, modelo)


def validar_exclusao_modelo(modelo):
    if modelo["veiculos"]:
        raise RegraNegocio("O modelo possui veículos cadastrados e não pode ser excluído.")


def excluir_modelo(modelo):
    validar_exclusao_modelo(modelo)
    dao.modelos.excluir(modelo["cod_modelo"])
