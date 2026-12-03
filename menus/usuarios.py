import servicos.usuarios
from erros import RegraNegocio
from menus.base import Cancelado, confirmar, data_br, escolher, ler_senha, ler_texto, menu, tabela, titulo


def menu_usuarios(usuario_logado):
    menu("Usuários do sistema", [
        ("Listar usuários", listar),
        ("Novo administrador", novo_admin),
        ("Criar acesso de vendedor", novo_acesso_vendedor),
        ("Redefinir senha", redefinir_senha),
        ("Ativar ou desativar usuário", lambda: alternar_ativo(usuario_logado)),
    ])


def colunas(usuario):
    return [usuario["login"], usuario["perfil"], usuario["nome_vendedor"],
            "ativo" if usuario["ativo"] else "inativo"]


def listar():
    titulo("Usuários do sistema")
    tabela(
        ["Código", "Usuário", "Perfil", "Vendedor", "Situação", "Criado em"],
        [[u["cod_usuario"], *colunas(u), data_br(u["criado_em"])] for u in servicos.usuarios.listar()],
    )


def selecionar():
    return escolher(servicos.usuarios.listar(), ["Usuário", "Perfil", "Vendedor", "Situação"], colunas)


def ler_login(sugestao=None):
    return ler_texto("Usuário", maximo=30, ajustar=str.lower, validar=servicos.usuarios.validar_login_livre,
                     atual=sugestao)


def ler_nova_senha(rotulo="Nova senha"):
    while True:
        senha = ler_senha(rotulo)
        try:
            servicos.usuarios.validar_senha(senha)
        except RegraNegocio as erro:
            print(erro)
            continue
        if ler_senha("Repita a senha") != senha:
            print("As senhas não conferem.")
            continue
        return senha


def criar_admin():
    login = ler_login()
    senha = ler_nova_senha("Senha")
    servicos.usuarios.criar(login, senha, "admin")
    print(f"Administrador {login} criado.")


def novo_admin():
    titulo("Novo administrador")
    criar_admin()


def criar_acesso(vendedor):
    login = ler_login(servicos.usuarios.sugerir_login(vendedor))
    senha = ler_nova_senha("Senha")
    servicos.usuarios.criar(login, senha, "vendedor", vendedor["matricula"])
    print(f"Acesso criado. O vendedor entra com o usuário {login}.")


def novo_acesso_vendedor():
    titulo("Criar acesso de vendedor")
    vendedor = escolher(servicos.usuarios.vendedores_sem_acesso(), ["Matrícula", "Nome", "Filial"],
                        lambda v: [v["matricula"], v["nome"], v["filial"]])
    criar_acesso(vendedor)


def redefinir_senha():
    titulo("Redefinir senha")
    usuario = selecionar()
    servicos.usuarios.alterar_senha(usuario["cod_usuario"], ler_nova_senha())
    print(f"Senha de {usuario['login']} redefinida.")


def alternar_ativo(usuario_logado):
    titulo("Ativar ou desativar usuário")
    usuario = selecionar()
    servicos.usuarios.validar_troca_situacao(usuario, usuario_logado)
    acao = "Desativar" if usuario["ativo"] else "Ativar"
    if not confirmar(f"{acao} o usuário {usuario['login']}?"):
        raise Cancelado
    servicos.usuarios.alternar_ativo(usuario, usuario_logado)
    print(f"Usuário {usuario['login']} {'desativado' if usuario['ativo'] else 'ativado'}.")


def alterar_minha_senha(usuario):
    titulo("Alterar minha senha")
    servicos.usuarios.conferir_senha_atual(usuario, ler_senha("Senha atual"))
    servicos.usuarios.alterar_senha(usuario["cod_usuario"], ler_nova_senha())
    print("Senha alterada.")
