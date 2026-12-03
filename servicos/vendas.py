from datetime import date

import dao.vendas
from erros import RegistroDuplicado, RegraNegocio
from servicos.limites import CENTAVO

FORMAS_PAGAMENTO = ["PIX", "Dinheiro", "Cartão", "Boleto", "Financiamento"]


def listar(inicio=None, fim=None, matricula=None, cpf=None):
    return dao.vendas.listar(inicio, fim, matricula, cpf)


def buscar_itens(num_venda):
    return dao.vendas.itens(num_venda)


def buscar_financiamento(num_venda):
    return dao.vendas.financiamento(num_venda)


def subtotal(itens):
    return sum(item["valor_negociado"] for item in itens)


def calcular_parcela(valor_financiado, taxa_mensal, parcelas):
    if taxa_mensal == 0:
        return (valor_financiado / parcelas).quantize(CENTAVO)
    juros = taxa_mensal / 100
    return (valor_financiado * juros / (1 - (1 + juros) ** -parcelas)).quantize(CENTAVO)


def total_a_pagar(financiamento):
    return financiamento["valor_entrada"] + financiamento["num_parcelas"] * financiamento["valor_parcela"]


def montar_financiamento(total, banco, entrada, parcelas, taxa):
    if entrada >= total:
        raise RegraNegocio("A entrada deve ser menor que o total da venda.")
    if parcelas < 1:
        raise RegraNegocio("O financiamento precisa de pelo menos uma parcela.")
    return {
        "banco": banco,
        "valor_entrada": entrada,
        "num_parcelas": parcelas,
        "taxa_juros": taxa,
        "valor_parcela": calcular_parcela(total - entrada, taxa, parcelas),
    }


def registrar(venda, itens, financiamento=None):
    if not itens:
        raise RegraNegocio("A venda precisa de pelo menos um veículo.")
    valor_total = subtotal(itens) - venda["desconto"]
    if valor_total <= 0:
        raise RegraNegocio("O desconto deve ser menor que o valor dos veículos.")
    if venda["data_venda"] > date.today():
        raise RegraNegocio("A data da venda não pode ser futura.")
    if (venda["forma_pagamento"] == "Financiamento") != (financiamento is not None):
        raise RegraNegocio("O financiamento só é informado quando a forma de pagamento é Financiamento.")
    try:
        return dao.vendas.registrar({**venda, "valor_total": valor_total}, itens, financiamento)
    except RegistroDuplicado:
        raise RegraNegocio("Venda não registrada: um dos veículos já foi vendido.") from None


def cancelar(num_venda):
    dao.vendas.cancelar(num_venda)
