import servicos.catalogo
from menus.base import Cancelado, confirmar, escolher, ler_opcao, ler_texto, menu, tabela, titulo
from servicos.catalogo import CATEGORIAS, COMBUSTIVEIS


def menu_catalogo():
    menu("Marcas e modelos", [
        ("Listar marcas", listar_marcas),
        ("Cadastrar marca", cadastrar_marca),
        ("Editar marca", editar_marca),
        ("Excluir marca", excluir_marca),
        ("Listar modelos", listar_modelos),
        ("Cadastrar modelo", cadastrar_modelo),
        ("Editar modelo", editar_modelo),
        ("Excluir modelo", excluir_modelo),
    ])


def listar_marcas():
    titulo("Marcas")
    tabela(
        ["Código", "Marca", "País de origem", ">Modelos"],
        [[m["cod_marca"], m["nome"], m["pais_origem"], m["modelos"]] for m in servicos.catalogo.listar_marcas()],
    )


def selecionar_marca():
    return escolher(servicos.catalogo.listar_marcas(), ["Marca", "País de origem"],
                    lambda m: [m["nome"], m["pais_origem"]])


def formulario_marca(atual=None):
    atual = atual or {}

    def validar_nome(nome):
        servicos.catalogo.validar_nome_marca(nome, atual.get("cod_marca"))

    return {
        "nome": ler_texto("Nome", maximo=50, validar=validar_nome, atual=atual.get("nome")),
        "pais_origem": ler_texto("País de origem", maximo=50, obrigatorio=False,
                                 atual=atual.get("pais_origem")),
    }


def cadastrar_marca():
    titulo("Cadastrar marca")
    servicos.catalogo.cadastrar_marca(formulario_marca())
    print("Marca cadastrada.")


def editar_marca():
    titulo("Editar marca")
    marca = selecionar_marca()
    print("Deixe em branco para manter o valor atual.")
    servicos.catalogo.atualizar_marca(marca["cod_marca"], formulario_marca(marca))
    print("Marca atualizada.")


def excluir_marca():
    titulo("Excluir marca")
    marca = selecionar_marca()
    servicos.catalogo.validar_exclusao_marca(marca)
    if not confirmar(f"Excluir a marca {marca['nome']}?"):
        raise Cancelado
    servicos.catalogo.excluir_marca(marca)
    print("Marca excluída.")


def listar_modelos():
    titulo("Modelos")
    tabela(
        ["Código", "Marca", "Modelo", "Categoria", "Motorização", "Combustível", ">Veículos"],
        [[m["cod_modelo"], m["marca"], m["nome"], m["categoria"], m["motorizacao"],
          m["tipo_combustivel"], m["veiculos"]] for m in servicos.catalogo.listar_modelos()],
    )


def selecionar_modelo():
    return escolher(servicos.catalogo.listar_modelos(), ["Marca", "Modelo", "Motorização", "Combustível"],
                    lambda m: [m["marca"], m["nome"], m["motorizacao"], m["tipo_combustivel"]])


def formulario_modelo(atual=None):
    atual = atual or {}
    return {
        "nome": ler_texto("Nome do modelo", maximo=60, atual=atual.get("nome")),
        "categoria": ler_opcao("Categoria", CATEGORIAS, atual=atual.get("categoria")),
        "motorizacao": ler_texto("Motorização", maximo=40, obrigatorio=False,
                                 atual=atual.get("motorizacao")),
        "tipo_combustivel": ler_opcao("Combustível", COMBUSTIVEIS,
                                      atual=atual.get("tipo_combustivel")),
    }


def cadastrar_modelo():
    titulo("Cadastrar modelo")
    print("Marca do modelo:")
    marca = selecionar_marca()
    dados = formulario_modelo()
    servicos.catalogo.cadastrar_modelo({**dados, "cod_marca": marca["cod_marca"]})
    print("Modelo cadastrado.")


def editar_modelo():
    titulo("Editar modelo")
    modelo = selecionar_modelo()
    print("Deixe em branco para manter o valor atual.")
    dados = formulario_modelo(modelo)
    dados["cod_marca"] = modelo["cod_marca"]
    if confirmar("Alterar a marca do modelo?"):
        dados["cod_marca"] = selecionar_marca()["cod_marca"]
    servicos.catalogo.atualizar_modelo(modelo["cod_modelo"], dados)
    print("Modelo atualizado.")


def excluir_modelo():
    titulo("Excluir modelo")
    modelo = selecionar_modelo()
    servicos.catalogo.validar_exclusao_modelo(modelo)
    if not confirmar(f"Excluir o modelo {modelo['marca']} {modelo['nome']}?"):
        raise Cancelado
    servicos.catalogo.excluir_modelo(modelo)
    print("Modelo excluído.")
