from datetime import date

import servicos.test_drives
from erros import RegraNegocio
from menus import clientes, veiculos
from menus.base import (Cancelado, confirmar, data_br, escolher, hora_br, ler_data, ler_hora, ler_inteiro,
                        menu, tabela, telefone_br, titulo)
from servicos.test_drives import ABERTURA, DURACAO_MINIMA, ULTIMO_INICIO


def menu_test_drives():
    menu("Test-drives", [
        ("Agendar test-drive", agendar),
        ("Próximos test-drives", proximos),
        ("Histórico de test-drives", historico),
        ("Cancelar test-drive", cancelar),
    ])


def veiculo(test_drive):
    return f"{test_drive['marca']} {test_drive['modelo']}"


def ler_horario(chassi, cpf):
    while True:
        data = ler_data("Data (dd/mm/aaaa)", minima=date.today())
        hora = ler_hora("Hora (08:00 às 17:45)", minima=ABERTURA, maxima=ULTIMO_INICIO)
        duracao = ler_inteiro("Duração em minutos", minimo=DURACAO_MINIMA, atual=30)
        try:
            servicos.test_drives.validar_horario(data, hora, duracao)
        except RegraNegocio as erro:
            print(erro)
        else:
            conflitos = servicos.test_drives.conflitos(data, hora, duracao, chassi, cpf)
            if not conflitos:
                return data, hora, duracao
            print("\nHorário indisponível. Já existe test-drive do veículo ou do cliente nesse período:")
            tabela(
                ["Hora", ">Minutos", "Cliente", "Veículo"],
                [[hora_br(t["hora"]), t["duracao_min"], t["cliente"], veiculo(t)] for t in conflitos],
            )
        if not confirmar("Tentar outro horário?"):
            raise Cancelado


def agendar():
    titulo("Agendar test-drive")
    print("Cliente:")
    cliente = clientes.selecionar(permitir_cadastro=True)
    servicos.test_drives.validar_cliente(cliente)
    print("\nVeículo (somente veículos em estoque):")
    escolhido = veiculos.selecionar(disponiveis=True)
    print()
    data, hora, duracao = ler_horario(escolhido["chassi"], cliente["cpf"])
    codigo = servicos.test_drives.agendar(cliente, escolhido, data, hora, duracao)
    print(f"Test-drive {codigo} agendado para {data_br(data)} às {hora_br(hora)}, "
          f"{veiculos.nome(escolhido)} na filial {escolhido['filial']}.")


def proximos():
    titulo("Próximos test-drives")
    tabela(
        ["Código", "Data", "Hora", ">Minutos", "Cliente", "Telefone", "Veículo", "Filial"],
        [[t["cod_test_drive"], data_br(t["data_test_drive"]), hora_br(t["hora"]), t["duracao_min"],
          t["cliente"], telefone_br(t["telefone"]), veiculo(t), t["filial"]]
         for t in servicos.test_drives.proximos()],
    )


def historico():
    titulo("Histórico de test-drives")
    tabela(
        ["Código", "Data", "Hora", ">Minutos", "Cliente", "Veículo", "Filial", "Status"],
        [[t["cod_test_drive"], data_br(t["data_test_drive"]), hora_br(t["hora"]), t["duracao_min"],
          t["cliente"], veiculo(t), t["filial"], servicos.test_drives.status(t)]
         for t in servicos.test_drives.listar()],
    )


def cancelar():
    titulo("Cancelar test-drive")
    test_drive = escolher(servicos.test_drives.proximos(), ["Data", "Hora", "Cliente", "Veículo"],
                          lambda t: [data_br(t["data_test_drive"]), hora_br(t["hora"]), t["cliente"], veiculo(t)])
    if not confirmar(f"Cancelar o test-drive de {test_drive['cliente']}?"):
        raise Cancelado
    servicos.test_drives.cancelar(test_drive)
    print("Test-drive cancelado.")
