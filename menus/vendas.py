from datetime import date
from decimal import Decimal

import servicos.vendas
import servicos.vendedores
from menus import clientes, veiculos, vendedores
from menus.base import (Cancelado, confirmar, cpf_br, data_br, escolher, ficha, ler_data, ler_inteiro,
                        ler_opcao, ler_texto, ler_valor, menu, moeda, percentual, tabela, titulo)
from servicos.limites import CENTAVO, LIMITE_PARCELAS, LIMITE_PERCENTUAL, LIMITE_VALOR
from servicos.vendas import FORMAS_PAGAMENTO


def menu_admin():
    menu("Vendas", [
        ("Nova venda", nova_venda),
        ("Listar vendas", listar),
        ("Detalhes da venda", detalhar),
        ("Cancelar venda", cancelar),
    ])


def escolher_veiculos():
    itens = []
    while True:
        print(f"\nVeículo {len(itens) + 1} da venda:")
        veiculo = veiculos.selecionar(disponiveis=True, ignorar=[item["chassi"] for item in itens])
        valor = ler_valor("Valor negociado (R$)", minimo=CENTAVO, maximo=LIMITE_VALOR,
                          atual=veiculo["preco_venda"])
        itens.append({**veiculo, "valor_negociado": valor})
        if not confirmar("Adicionar outro veículo a esta venda?"):
            return itens


def ler_financiamento(total):
    print("\nDados do financiamento:")
    banco = ler_texto("Banco", maximo=60)
    entrada = ler_valor("Valor da entrada (R$)", maximo=total - CENTAVO, atual=Decimal("0"))
    parcelas = ler_inteiro("Número de parcelas", minimo=1, maximo=LIMITE_PARCELAS)
    taxa = ler_valor("Taxa de juros (% ao mês)", maximo=LIMITE_PERCENTUAL)
    financiamento = servicos.vendas.montar_financiamento(total, banco, entrada, parcelas, taxa)
    print(f"Parcela calculada pela tabela Price: {parcelas}x de {moeda(financiamento['valor_parcela'])}")
    return financiamento


def mostrar_itens(itens):
    tabela(
        ["Chassi", "Veículo", "Cor", ">Ano", ">Preço de tabela", ">Valor negociado"],
        [[i["chassi"], f"{i['marca']} {i['modelo']}", i["cor"], i["ano_modelo"],
          moeda(i["preco_venda"]), moeda(i["valor_negociado"])] for i in itens],
    )


def mostrar_financiamento(fin, valor_total):
    total_pago = servicos.vendas.total_a_pagar(fin)
    ficha([
        ("Banco", fin["banco"]),
        ("Entrada", moeda(fin["valor_entrada"])),
        ("Valor financiado", moeda(valor_total - fin["valor_entrada"])),
        ("Parcelas", f"{fin['num_parcelas']}x de {moeda(fin['valor_parcela'])}"),
        ("Taxa de juros", f"{percentual(fin['taxa_juros'])} ao mês"),
        ("Total a pagar", moeda(total_pago)),
        ("Juros totais", moeda(total_pago - valor_total)),
    ])


def nova_venda(matricula=None):
    titulo("Nova venda")
    print("Cliente:")
    cliente = clientes.selecionar(permitir_cadastro=True)
    vendedor = servicos.vendedores.buscar(matricula) if matricula else None
    if vendedor is None:
        print("\nVendedor responsável:")
        vendedor = vendedores.selecionar()
    itens = escolher_veiculos()
    subtotal = servicos.vendas.subtotal(itens)
    print(f"\nSubtotal: {moeda(subtotal)}")
    desconto = ler_valor("Desconto (R$)", maximo=subtotal - CENTAVO, atual=Decimal("0"))
    total = subtotal - desconto
    print(f"Total da venda: {moeda(total)}")
    data_venda = ler_data("Data da venda", maxima=date.today(), atual=date.today())
    forma_pagamento = ler_opcao("Forma de pagamento", FORMAS_PAGAMENTO)
    financiamento = ler_financiamento(total) if forma_pagamento == "Financiamento" else None

    titulo("Resumo da venda")
    ficha([
        ("Cliente", f"{cliente['nome']} ({cpf_br(cliente['cpf'])})"),
        ("Vendedor", f"{vendedor['nome']} ({vendedor['matricula']})"),
        ("Data", data_br(data_venda)),
    ])
    print()
    mostrar_itens(itens)
    print()
    ficha([
        ("Subtotal", moeda(subtotal)),
        ("Desconto", moeda(desconto)),
        ("Total", moeda(total)),
        ("Pagamento", forma_pagamento),
    ])
    if financiamento:
        print()
        mostrar_financiamento(financiamento, total)
    print()
    if not confirmar("Confirmar a venda?"):
        raise Cancelado("Venda descartada.")

    num_venda = servicos.vendas.registrar({
        "data_venda": data_venda,
        "desconto": desconto,
        "forma_pagamento": forma_pagamento,
        "cpf_cliente": cliente["cpf"],
        "matricula_vendedor": vendedor["matricula"],
    }, itens, financiamento)
    print(f"Venda número {num_venda} registrada.")


def mostrar_vendas(vendas):
    tabela(
        ["Venda", "Data", "Cliente", "Vendedor", ">Veículos", "Pagamento", ">Desconto", ">Total"],
        [[v["num_venda"], data_br(v["data_venda"]), v["cliente"], v["vendedor"], v["qtd_veiculos"],
          v["forma_pagamento"], moeda(v["desconto"]), moeda(v["valor_total"])] for v in vendas],
    )
    if vendas:
        print(f"\n{len(vendas)} venda(s), somando {moeda(sum(v['valor_total'] for v in vendas))}.")


def listar():
    titulo("Listar vendas")
    print("Deixe em branco para não filtrar por período.")
    inicio = ler_data("Data inicial", obrigatorio=False)
    fim = ler_data("Data final", minima=inicio, obrigatorio=False)
    print()
    mostrar_vendas(servicos.vendas.listar(inicio, fim))


def minhas_vendas(matricula):
    titulo("Minhas vendas")
    mostrar_vendas(servicos.vendas.listar(matricula=matricula))


def selecionar(matricula=None):
    return escolher(servicos.vendas.listar(matricula=matricula), ["Venda", "Data", "Cliente", ">Total"],
                    lambda v: [v["num_venda"], data_br(v["data_venda"]), v["cliente"], moeda(v["valor_total"])])


def mostrar_detalhes(venda):
    titulo(f"Venda número {venda['num_venda']}")
    ficha([
        ("Data", data_br(venda["data_venda"])),
        ("Cliente", f"{venda['cliente']} ({cpf_br(venda['cpf_cliente'])})"),
        ("Vendedor", f"{venda['vendedor']} ({venda['matricula_vendedor']})"),
        ("Filial", venda["filial"]),
        ("Pagamento", venda["forma_pagamento"]),
        ("Desconto", moeda(venda["desconto"])),
        ("Valor total", moeda(venda["valor_total"])),
    ])
    titulo("Veículos")
    mostrar_itens(servicos.vendas.buscar_itens(venda["num_venda"]))
    financiamento = servicos.vendas.buscar_financiamento(venda["num_venda"])
    if financiamento:
        titulo("Financiamento")
        mostrar_financiamento(financiamento, venda["valor_total"])


def detalhar(matricula=None):
    titulo("Detalhes da venda")
    mostrar_detalhes(selecionar(matricula))


def cancelar():
    titulo("Cancelar venda")
    venda = selecionar()
    mostrar_detalhes(venda)
    print()
    if not confirmar(f"Cancelar a venda {venda['num_venda']}? Os veículos voltarão para o estoque."):
        raise Cancelado
    servicos.vendas.cancelar(venda["num_venda"])
    print(f"Venda {venda['num_venda']} cancelada.")
