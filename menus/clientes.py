from datetime import date

import servicos.clientes
import servicos.test_drives
import servicos.vendas
from menus.base import (Cancelado, confirmar, cpf_br, data_br, escolher, ficha, hora_br, ler_data, ler_texto,
                        menu, moeda, tabela, telefone_br, titulo)
from servicos.validacao import somente_digitos, validar_email, validar_telefone


def menu_clientes(admin):
    opcoes = [
        ("Listar clientes", listar),
        ("Buscar cliente", buscar),
        ("Ficha do cliente", ver_ficha),
        ("Cadastrar cliente", cadastrar),
        ("Editar cliente", editar),
    ]
    if admin:
        opcoes.append(("Excluir cliente", excluir))
    menu("Clientes", opcoes)


def mostrar(clientes):
    tabela(
        ["CPF", "Nome", "Nascimento", "Telefone", "E-mail", ">Compras"],
        [[cpf_br(c["cpf"]), c["nome"], data_br(c["data_nascimento"]), telefone_br(c["telefone"]),
          c["email"], c["compras"]] for c in clientes],
    )


def listar():
    titulo("Clientes")
    mostrar(servicos.clientes.listar())


def buscar():
    titulo("Buscar cliente")
    termo = ler_texto("Nome ou CPF")
    print()
    mostrar(servicos.clientes.listar(termo))


def selecionar(permitir_cadastro=False):
    termo = ler_texto("CPF ou nome do cliente (Enter lista todos)", obrigatorio=False) or ""
    clientes = servicos.clientes.listar(termo)
    if not clientes and permitir_cadastro and confirmar("Nenhum cliente encontrado. Cadastrar agora?"):
        return cadastrar()
    return escolher(clientes, ["CPF", "Nome", "Telefone"],
                    lambda c: [cpf_br(c["cpf"]), c["nome"], telefone_br(c["telefone"])])


def ver_ficha():
    titulo("Ficha do cliente")
    cliente = selecionar()
    titulo(cliente["nome"])
    ficha([
        ("CPF", cpf_br(cliente["cpf"])),
        ("Nascimento", data_br(cliente["data_nascimento"])),
        ("Telefone", telefone_br(cliente["telefone"])),
        ("E-mail", cliente["email"]),
        ("Endereço", cliente["endereco"]),
    ])
    titulo("Compras")
    tabela(
        ["Venda", "Data", "Vendedor", ">Veículos", "Pagamento", ">Total"],
        [[v["num_venda"], data_br(v["data_venda"]), v["vendedor"], v["qtd_veiculos"],
          v["forma_pagamento"], moeda(v["valor_total"])] for v in servicos.vendas.listar(cpf=cliente["cpf"])],
    )
    titulo("Test-drives")
    tabela(
        ["Data", "Hora", "Veículo", "Filial"],
        [[data_br(t["data_test_drive"]), hora_br(t["hora"]), f"{t['marca']} {t['modelo']}", t["filial"]]
         for t in servicos.test_drives.listar(cpf=cliente["cpf"])],
    )


def formulario(atual=None):
    atual = atual or {}
    return {
        "nome": ler_texto("Nome", maximo=100, atual=atual.get("nome")),
        "data_nascimento": ler_data("Data de nascimento (dd/mm/aaaa)", minima=date(1900, 1, 1),
                                    maxima=date.today(), obrigatorio=False,
                                    atual=atual.get("data_nascimento")),
        "telefone": ler_texto("Telefone com DDD", maximo=15, ajustar=somente_digitos,
                              validar=validar_telefone, obrigatorio=False, atual=atual.get("telefone"),
                              exibir=telefone_br),
        "email": ler_texto("E-mail", ajustar=str.lower, validar=validar_email, obrigatorio=False,
                           atual=atual.get("email")),
        "endereco": ler_texto("Endereço", maximo=150, obrigatorio=False, atual=atual.get("endereco")),
    }


def cadastrar():
    titulo("Cadastrar cliente")
    cpf = ler_texto("CPF", ajustar=somente_digitos, validar=servicos.clientes.validar_cpf_livre)
    cliente = servicos.clientes.cadastrar({**formulario(), "cpf": cpf})
    print("Cliente cadastrado.")
    return cliente


def editar():
    titulo("Editar cliente")
    cliente = selecionar()
    print("Deixe em branco para manter o valor atual.")
    servicos.clientes.atualizar(cliente["cpf"], formulario(cliente))
    print("Cliente atualizado.")


def excluir():
    titulo("Excluir cliente")
    cliente = selecionar()
    servicos.clientes.validar_exclusao(cliente)
    if not confirmar(f"Excluir o cliente {cliente['nome']}?"):
        raise Cancelado
    servicos.clientes.excluir(cliente)
    print("Cliente excluído.")
