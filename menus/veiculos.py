import servicos.test_drives
import servicos.veiculos
from menus.base import (Cancelado, confirmar, data_br, escolher, ficha, hora_br, inteiro_br, ler_inteiro,
                        ler_opcao, ler_texto, ler_valor, menu, moeda, tabela, titulo)
from menus.catalogo import selecionar_modelo
from menus.filiais import selecionar as selecionar_filial
from servicos.limites import CENTAVO, LIMITE_QUILOMETRAGEM, LIMITE_VALOR
from servicos.validacao import normalizar_placa
from servicos.veiculos import ANO_MINIMO, SITUACOES


def menu_admin():
    menu("Veículos", [
        ("Estoque disponível", estoque),
        ("Buscar no estoque", buscar_estoque),
        ("Todos os veículos", listar_todos),
        ("Ficha do veículo", ver_ficha),
        ("Cadastrar veículo", cadastrar),
        ("Editar veículo", editar),
        ("Excluir veículo", excluir),
    ])


def menu_vendedor():
    menu("Estoque de veículos", [
        ("Estoque disponível", estoque),
        ("Buscar no estoque", buscar_estoque),
        ("Ficha do veículo", ver_ficha),
    ])


def nome(veiculo):
    return f"{veiculo['marca']} {veiculo['modelo']}"


def status(veiculo):
    if servicos.veiculos.disponivel(veiculo):
        return "Disponível"
    return f"Vendido (venda {veiculo['num_venda']})"


def mostrar_estoque(veiculos):
    tabela(
        ["Chassi", "Veículo", "Cor", ">Ano", "Situação", ">Km", ">Preço", "Filial"],
        [[v["chassi"], nome(v), v["cor"], v["ano_modelo"], v["situacao"],
          inteiro_br(v["quilometragem"]), moeda(v["preco_venda"]), v["filial"]] for v in veiculos],
    )
    if veiculos:
        total = sum(v["preco_venda"] for v in veiculos)
        print(f"\n{len(veiculos)} veículo(s) em estoque, somando {moeda(total)}.")


def estoque():
    titulo("Estoque disponível")
    mostrar_estoque(servicos.veiculos.estoque())


def buscar_estoque():
    titulo("Buscar no estoque")
    print("Deixe em branco o que não quiser filtrar.")
    termo = ler_texto("Marca, modelo ou cor", obrigatorio=False) or ""
    filial = ler_texto("Filial", obrigatorio=False) or ""
    situacao = ler_opcao("Situação", SITUACOES, obrigatorio=False)
    preco_maximo = ler_valor("Preço máximo (R$)", obrigatorio=False)
    print()
    mostrar_estoque(servicos.veiculos.estoque(termo, filial, situacao, preco_maximo))


def listar_todos():
    titulo("Todos os veículos")
    tabela(
        ["Chassi", "Placa", "Veículo", ">Ano", "Situação", ">Preço", "Filial", "Status"],
        [[v["chassi"], v["placa"], nome(v), f"{v['ano_fabricacao']}/{v['ano_modelo']}", v["situacao"],
          moeda(v["preco_venda"]), v["filial"], status(v)] for v in servicos.veiculos.listar()],
    )


def selecionar(disponiveis=False, ignorar=()):
    termo = ler_texto("Chassi, placa, marca ou modelo (Enter lista todos)", obrigatorio=False) or ""
    veiculos = [v for v in servicos.veiculos.listar(termo, disponiveis) if v["chassi"] not in ignorar]
    return escolher(veiculos, ["Chassi", "Veículo", "Cor", ">Ano", ">Preço", "Filial"],
                    lambda v: [v["chassi"], nome(v), v["cor"], v["ano_modelo"],
                               moeda(v["preco_venda"]), v["filial"]])


def ver_ficha():
    titulo("Ficha do veículo")
    v = selecionar()
    titulo(f"{nome(v)} - {v['chassi']}")
    ficha([
        ("Chassi", v["chassi"]),
        ("Placa", v["placa"]),
        ("Marca", v["marca"]),
        ("Modelo", v["modelo"]),
        ("Categoria", v["categoria"]),
        ("Motorização", v["motorizacao"]),
        ("Combustível", v["tipo_combustivel"]),
        ("Cor", v["cor"]),
        ("Ano fabricação/modelo", f"{v['ano_fabricacao']}/{v['ano_modelo']}"),
        ("Quilometragem", f"{inteiro_br(v['quilometragem'])} km"),
        ("Situação", v["situacao"]),
        ("Preço de venda", moeda(v["preco_venda"])),
        ("Filial", v["filial"]),
        ("Status", status(v)),
        ("Valor negociado", moeda(v["valor_negociado"])),
    ])
    titulo("Test-drives do veículo")
    tabela(
        ["Data", "Hora", ">Minutos", "Cliente"],
        [[data_br(t["data_test_drive"]), hora_br(t["hora"]), t["duracao_min"], t["cliente"]]
         for t in servicos.test_drives.listar(chassi=v["chassi"])],
    )


def formulario(atual=None):
    atual = atual or {}
    chassi = atual.get("chassi")

    def validar_placa(placa):
        servicos.veiculos.validar_placa_livre(placa, chassi)

    placa = ler_texto("Placa (opcional)", ajustar=normalizar_placa, validar=validar_placa,
                      obrigatorio=False, atual=atual.get("placa"))
    cor = ler_texto("Cor", maximo=30, atual=atual.get("cor"))
    ano_fabricacao = ler_inteiro("Ano de fabricação", minimo=ANO_MINIMO, maximo=servicos.veiculos.ano_maximo(),
                                 atual=atual.get("ano_fabricacao"))
    ano_modelo_atual = atual.get("ano_modelo")
    if ano_modelo_atual not in (ano_fabricacao, ano_fabricacao + 1):
        ano_modelo_atual = None
    ano_modelo = ler_inteiro("Ano do modelo", minimo=ano_fabricacao, maximo=ano_fabricacao + 1,
                             atual=ano_modelo_atual)
    situacao = ler_opcao("Situação", SITUACOES, atual=atual.get("situacao"))
    quilometragem = ler_inteiro("Quilometragem", maximo=LIMITE_QUILOMETRAGEM, atual=atual.get("quilometragem", 0))
    preco_venda = ler_valor("Preço de venda (R$)", minimo=CENTAVO,
                            maximo=LIMITE_VALOR, atual=atual.get("preco_venda"))
    return {
        "placa": placa,
        "cor": cor,
        "ano_fabricacao": ano_fabricacao,
        "ano_modelo": ano_modelo,
        "situacao": situacao,
        "quilometragem": quilometragem,
        "preco_venda": preco_venda,
    }


def cadastrar():
    titulo("Cadastrar veículo")
    chassi = ler_texto("Chassi", ajustar=str.upper, validar=servicos.veiculos.validar_chassi_livre)
    print("\nModelo do veículo:")
    modelo = selecionar_modelo()
    print("\nFilial onde o veículo ficará:")
    filial = selecionar_filial()
    print()
    dados = formulario()
    servicos.veiculos.cadastrar({**dados, "chassi": chassi, "cod_modelo": modelo["cod_modelo"],
                                 "cod_filial": filial["cod_filial"]})
    print("Veículo cadastrado.")


def editar():
    titulo("Editar veículo")
    print("Somente veículos em estoque podem ser alterados.")
    veiculo = selecionar(disponiveis=True)
    print("Deixe em branco para manter o valor atual.")
    dados = formulario(veiculo)
    dados["cod_modelo"] = veiculo["cod_modelo"]
    dados["cod_filial"] = veiculo["cod_filial"]
    if confirmar(f"Alterar o modelo ({nome(veiculo)})?"):
        dados["cod_modelo"] = selecionar_modelo()["cod_modelo"]
    if confirmar(f"Transferir de filial ({veiculo['filial']})?"):
        dados["cod_filial"] = selecionar_filial()["cod_filial"]
    servicos.veiculos.atualizar(veiculo, dados)
    print("Veículo atualizado.")


def excluir():
    titulo("Excluir veículo")
    print("Somente veículos em estoque e sem test-drives podem ser excluídos.")
    veiculo = selecionar(disponiveis=True)
    servicos.veiculos.validar_exclusao(veiculo)
    if not confirmar(f"Excluir o veículo {nome(veiculo)} ({veiculo['chassi']})?"):
        raise Cancelado
    servicos.veiculos.excluir(veiculo)
    print("Veículo excluído.")
