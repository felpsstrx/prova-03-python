import servicos.usuarios
from erros import RegraNegocio
from menus import catalogo, clientes, filiais, relatorios, test_drives, usuarios, veiculos, vendas, vendedores
from menus.base import ler_senha, menu, titulo

TENTATIVAS = 3


def iniciar():
    titulo("AutoMax - Concessionária de Veículos", "=")
    print("Ctrl+C cancela a operação em andamento.")
    if not servicos.usuarios.existe_admin():
        primeiro_acesso()
    while True:
        usuario = entrar()
        if usuario is None:
            return
        if usuario["perfil"] == "admin":
            painel_admin(usuario)
        else:
            painel_vendedor(usuario)
        titulo("AutoMax - Concessionária de Veículos", "=")


def primeiro_acesso():
    titulo("Primeiro acesso")
    print("Nenhum administrador cadastrado. Crie a conta de administrador do sistema.")
    usuarios.criar_admin()


def entrar():
    for _ in range(TENTATIVAS):
        print()
        login = input("Usuário (Enter para sair): ").strip().lower()
        if not login:
            return None
        try:
            return servicos.usuarios.entrar(login, ler_senha())
        except RegraNegocio as erro:
            print(erro)
    print("Número máximo de tentativas atingido.")
    return None


def painel_admin(usuario):
    menu(f"AutoMax | Administrador: {usuario['login']}", [
        ("Filiais", filiais.menu_filiais),
        ("Marcas e modelos", catalogo.menu_catalogo),
        ("Veículos", veiculos.menu_admin),
        ("Clientes", lambda: clientes.menu_clientes(admin=True)),
        ("Vendedores", vendedores.menu_vendedores),
        ("Vendas", vendas.menu_admin),
        ("Test-drives", test_drives.menu_test_drives),
        ("Relatórios", relatorios.menu_relatorios),
        ("Usuários do sistema", lambda: usuarios.menu_usuarios(usuario)),
        ("Alterar minha senha", lambda: usuarios.alterar_minha_senha(usuario)),
    ], saida="Sair")


def painel_vendedor(usuario):
    matricula = usuario["matricula_vendedor"]
    menu(f"AutoMax | Vendedor: {usuario['nome_vendedor']}", [
        ("Estoque de veículos", veiculos.menu_vendedor),
        ("Clientes", lambda: clientes.menu_clientes(admin=False)),
        ("Test-drives", test_drives.menu_test_drives),
        ("Nova venda", lambda: vendas.nova_venda(matricula)),
        ("Minhas vendas", lambda: vendas.minhas_vendas(matricula)),
        ("Detalhes de uma venda", lambda: vendas.detalhar(matricula)),
        ("Minha comissão", lambda: relatorios.minha_comissao(matricula)),
        ("Alterar minha senha", lambda: usuarios.alterar_minha_senha(usuario)),
    ], saida="Sair")
