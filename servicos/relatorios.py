from datetime import date

import dao.relatorios


def painel():
    return dao.relatorios.painel(date.today())


def estoque_por_filial():
    return dao.relatorios.estoque_por_filial()


def comissoes():
    return dao.relatorios.comissoes()


def comissao(matricula):
    return dao.relatorios.comissao(matricula)


def vendas_por_mes():
    return dao.relatorios.vendas_por_mes()


def vendas_por_filial():
    return dao.relatorios.vendas_por_filial()


def modelos_mais_vendidos():
    return dao.relatorios.modelos_mais_vendidos()


def conversao_test_drives():
    return dao.relatorios.conversao_test_drives(date.today())


def resumo_conversao(linhas):
    convertidos = sum(1 for t in linhas if t["num_venda"])
    return convertidos, convertidos * 100 // len(linhas)


def financiamentos():
    return dao.relatorios.financiamentos()
