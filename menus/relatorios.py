import servicos.relatorios
import servicos.vendas
from menus.base import data_br, ficha, menu, moeda, percentual, tabela, titulo


def menu_relatorios():
    menu("Relatórios", [
        ("Painel geral", painel),
        ("Estoque por filial", estoque_por_filial),
        ("Comissão dos vendedores", comissoes),
        ("Vendas por mês", vendas_por_mes),
        ("Vendas por filial", vendas_por_filial),
        ("Modelos mais vendidos", modelos_mais_vendidos),
        ("Conversão de test-drives em vendas", conversao_test_drives),
        ("Financiamentos", financiamentos),
    ])


def painel():
    dados = servicos.relatorios.painel()
    titulo("Painel geral")
    ficha([
        ("Veículos em estoque", f"{dados['estoque_qtd']} ({moeda(dados['estoque_valor'])})"),
        ("Veículos vendidos", dados["vendidos"]),
        ("Vendas no mês atual", f"{dados['vendas_mes']} ({moeda(dados['faturamento_mes'])})"),
        ("Faturamento total", moeda(dados["faturamento_total"])),
        ("Ticket médio", moeda(dados["ticket_medio"])),
        ("Clientes cadastrados", dados["clientes"]),
        ("Test-drives a partir de hoje", dados["test_drives_agendados"]),
    ])


def estoque_por_filial():
    titulo("Estoque por filial")
    linhas = servicos.relatorios.estoque_por_filial()
    tabela(
        ["Filial", ">Veículos", ">Novos", ">Seminovos", ">Valor em estoque"],
        [[e["filial"], e["qtd"], e["novos"], e["seminovos"], moeda(e["valor_total"])] for e in linhas],
    )


def comissoes():
    titulo("Comissão dos vendedores")
    linhas = servicos.relatorios.comissoes()
    tabela(
        ["Matrícula", "Vendedor", ">Vendas", ">Total vendido", ">Comissão"],
        [[c["matricula"], c["vendedor"], c["qtd_vendas"], moeda(c["total_vendido"]), moeda(c["comissao"])]
         for c in linhas],
    )
    if linhas:
        print(f"\nTotal de comissões: {moeda(sum(c['comissao'] for c in linhas))}")


def minha_comissao(matricula):
    dados = servicos.relatorios.comissao(matricula)
    titulo("Minha comissão")
    ficha([
        ("Vendedor", f"{dados['vendedor']} ({dados['matricula']})"),
        ("Filial", dados["filial"]),
        ("Percentual de comissão", percentual(dados["percentual_comissao"])),
        ("Vendas realizadas", dados["qtd_vendas"]),
        ("Total vendido", moeda(dados["total_vendido"])),
        ("Comissão acumulada", moeda(dados["comissao"])),
    ])


def vendas_por_mes():
    titulo("Vendas por mês")
    tabela(
        ["Mês", ">Vendas", ">Descontos", ">Faturamento"],
        [[v["mes"].strftime("%m/%Y"), v["qtd"], moeda(v["descontos"]), moeda(v["total"])]
         for v in servicos.relatorios.vendas_por_mes()],
    )


def vendas_por_filial():
    titulo("Vendas por filial")
    tabela(
        ["Filial", ">Vendas", ">Faturamento"],
        [[v["filial"], v["qtd"], moeda(v["total"])] for v in servicos.relatorios.vendas_por_filial()],
    )


def modelos_mais_vendidos():
    titulo("Modelos mais vendidos")
    tabela(
        ["Marca", "Modelo", ">Unidades", ">Valor negociado"],
        [[m["marca"], m["modelo"], m["qtd"], moeda(m["total"])]
         for m in servicos.relatorios.modelos_mais_vendidos()],
    )


def conversao_test_drives():
    titulo("Conversão de test-drives em vendas")
    linhas = servicos.relatorios.conversao_test_drives()
    tabela(
        ["Data", "Cliente", "Veículo testado", "Comprou", "Venda"],
        [[data_br(t["data_test_drive"]), t["cliente"], f"{t['marca']} {t['modelo']}",
          "sim" if t["num_venda"] else "não", t["num_venda"]] for t in linhas],
    )
    if linhas:
        convertidos, taxa = servicos.relatorios.resumo_conversao(linhas)
        print(f"\n{convertidos} de {len(linhas)} test-drives terminaram em compra do veículo testado ({taxa}%).")


def financiamentos():
    titulo("Financiamentos")
    tabela(
        ["Venda", "Data", "Cliente", "Banco", ">Entrada", ">Parcelas", ">Juros a.m.", ">Total a pagar"],
        [[f["num_venda"], data_br(f["data_venda"]), f["cliente"], f["banco"], moeda(f["valor_entrada"]),
          f"{f['num_parcelas']}x {moeda(f['valor_parcela'])}", percentual(f["taxa_juros"]),
          moeda(servicos.vendas.total_a_pagar(f))]
         for f in servicos.relatorios.financiamentos()],
    )
