import servicos.filiais
from menus.base import Cancelado, confirmar, escolher, ler_texto, menu, tabela, telefone_br, titulo
from servicos.validacao import somente_digitos, validar_telefone


def menu_filiais():
    menu("Filiais", [
        ("Listar filiais", listar),
        ("Cadastrar filial", cadastrar),
        ("Editar filial", editar),
        ("Excluir filial", excluir),
    ])


def listar():
    titulo("Filiais")
    tabela(
        ["Código", "Nome", "Cidade", "Telefone", "Endereço", ">Em estoque", ">Vendedores"],
        [[f["cod_filial"], f["nome"], f["cidade"], telefone_br(f["telefone"]), f["endereco"],
          f["estoque"], f["vendedores"]] for f in servicos.filiais.listar()],
    )


def selecionar():
    return escolher(servicos.filiais.listar(), ["Filial", "Cidade"], lambda f: [f["nome"], f["cidade"]])


def formulario(atual=None):
    atual = atual or {}
    return {
        "nome": ler_texto("Nome", maximo=80, atual=atual.get("nome")),
        "endereco": ler_texto("Endereço", maximo=150, obrigatorio=False, atual=atual.get("endereco")),
        "cidade": ler_texto("Cidade", maximo=60, atual=atual.get("cidade")),
        "telefone": ler_texto("Telefone com DDD", maximo=15, ajustar=somente_digitos, validar=validar_telefone,
                              obrigatorio=False, atual=atual.get("telefone"), exibir=telefone_br),
    }


def cadastrar():
    titulo("Cadastrar filial")
    servicos.filiais.cadastrar(formulario())
    print("Filial cadastrada.")


def editar():
    titulo("Editar filial")
    filial = selecionar()
    print("Deixe em branco para manter o valor atual.")
    servicos.filiais.atualizar(filial["cod_filial"], formulario(filial))
    print("Filial atualizada.")


def excluir():
    titulo("Excluir filial")
    filial = selecionar()
    servicos.filiais.validar_exclusao(filial)
    if not confirmar(f"Excluir a filial {filial['nome']}?"):
        raise Cancelado
    servicos.filiais.excluir(filial)
    print("Filial excluída.")
