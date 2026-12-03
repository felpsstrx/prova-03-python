from datetime import date

import servicos.relatorios
import servicos.vendas
import servicos.vendedores
from menus.base import (Cancelado, confirmar, cpf_br, data_br, escolher, ficha, ler_data, ler_inteiro,
                        ler_texto, ler_valor, menu, moeda, percentual, tabela, titulo)
from menus.filiais import selecionar as selecionar_filial
from menus.usuarios import criar_acesso
from servicos.limites import CENTAVO, LIMITE_MATRICULA, LIMITE_PERCENTUAL, LIMITE_SALARIO
from servicos.validacao import somente_digitos


def menu_vendedores():
    menu("Vendedores", [
        ("Listar vendedores", listar),
        ("Ficha do vendedor", ver_ficha),
        ("Cadastrar vendedor", cadastrar),
        ("Editar vendedor", editar),
        ("Excluir vendedor", excluir),
    ])


def listar():
    titulo("Vendedores")
    tabela(
        ["Matrícula", "Nome", "CPF", "Filial", "Admissão", ">Salário", ">Comissão", "Usuário"],
        [[v["matricula"], v["nome"], cpf_br(v["cpf"]), v["filial"], data_br(v["data_admissao"]),
          moeda(v["salario"]), percentual(v["percentual_comissao"]), v["login"]]
         for v in servicos.vendedores.listar()],
    )


def selecionar():
    return escolher(servicos.vendedores.listar(), ["Matrícula", "Nome", "Filial"],
                    lambda v: [v["matricula"], v["nome"], v["filial"]])


def ver_ficha():
    titulo("Ficha do vendedor")
    vendedor = selecionar()
    comissao = servicos.relatorios.comissao(vendedor["matricula"])
    titulo(vendedor["nome"])
    ficha([
        ("Matrícula", vendedor["matricula"]),
        ("CPF", cpf_br(vendedor["cpf"])),
        ("Filial", vendedor["filial"]),
        ("Admissão", data_br(vendedor["data_admissao"])),
        ("Salário", moeda(vendedor["salario"])),
        ("Comissão", percentual(vendedor["percentual_comissao"])),
        ("Usuário no sistema", vendedor["login"]),
        ("Vendas realizadas", comissao["qtd_vendas"]),
        ("Total vendido", moeda(comissao["total_vendido"])),
        ("Comissão acumulada", moeda(comissao["comissao"])),
    ])
    titulo("Vendas")
    tabela(
        ["Venda", "Data", "Cliente", ">Veículos", ">Total"],
        [[v["num_venda"], data_br(v["data_venda"]), v["cliente"], v["qtd_veiculos"], moeda(v["valor_total"])]
         for v in servicos.vendas.listar(matricula=vendedor["matricula"])],
    )


def ler_remuneracao(atual):
    return {
        "salario": ler_valor("Salário (R$)", minimo=CENTAVO, maximo=LIMITE_SALARIO,
                             atual=atual.get("salario")),
        "percentual_comissao": ler_valor("Comissão sobre vendas (%)", maximo=LIMITE_PERCENTUAL,
                                         atual=atual.get("percentual_comissao")),
    }


def cadastrar():
    titulo("Cadastrar vendedor")
    matricula = ler_inteiro("Matrícula", minimo=1, maximo=LIMITE_MATRICULA,
                            validar=servicos.vendedores.validar_matricula_livre,
                            atual=servicos.vendedores.proxima_matricula())
    vendedor = {
        "matricula": matricula,
        "nome": ler_texto("Nome", maximo=100),
        "cpf": ler_texto("CPF", ajustar=somente_digitos, validar=servicos.vendedores.validar_cpf_livre),
        "data_admissao": ler_data("Data de admissão", maxima=date.today(), atual=date.today()),
    }
    vendedor.update(ler_remuneracao({}))
    print("\nFilial do vendedor:")
    vendedor["cod_filial"] = selecionar_filial()["cod_filial"]
    servicos.vendedores.cadastrar(vendedor)
    print(f"Vendedor {vendedor['nome']} cadastrado com a matrícula {matricula}.")
    if confirmar("Criar o acesso ao sistema para este vendedor agora?"):
        criar_acesso(vendedor)


def editar():
    titulo("Editar vendedor")
    vendedor = selecionar()
    print("Deixe em branco para manter o valor atual.")
    dados = {"nome": ler_texto("Nome", maximo=100, atual=vendedor["nome"])}
    dados.update(ler_remuneracao(vendedor))
    dados["cod_filial"] = vendedor["cod_filial"]
    if confirmar(f"Transferir de filial ({vendedor['filial']})?"):
        dados["cod_filial"] = selecionar_filial()["cod_filial"]
    servicos.vendedores.atualizar(vendedor["matricula"], dados)
    print("Vendedor atualizado.")


def excluir():
    titulo("Excluir vendedor")
    vendedor = selecionar()
    servicos.vendedores.validar_exclusao(vendedor)
    if not confirmar(f"Excluir o vendedor {vendedor['nome']} e o seu acesso ao sistema?"):
        raise Cancelado
    servicos.vendedores.excluir(vendedor)
    print("Vendedor excluído.")
