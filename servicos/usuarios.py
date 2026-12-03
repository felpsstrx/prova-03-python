import bcrypt

import dao.usuarios
from erros import RegraNegocio
from servicos.validacao import sem_acentos, validar_login


def gerar_hash(senha):
    return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()


def senha_confere(login, senha):
    senha_hash = dao.usuarios.buscar_senha_hash(login)
    if senha_hash is None or len(senha.encode()) > 72:
        return False
    return bcrypt.checkpw(senha.encode(), senha_hash.encode())


def existe_admin():
    return dao.usuarios.existe_admin()


def listar():
    return dao.usuarios.listar()


def vendedores_sem_acesso():
    return dao.usuarios.vendedores_sem_acesso()


def entrar(login, senha):
    if not senha_confere(login, senha):
        raise RegraNegocio("Usuário ou senha inválidos.")
    usuario = dao.usuarios.buscar_por_login(login)
    if not usuario["ativo"]:
        raise RegraNegocio("Usuário desativado. Procure o administrador.")
    return usuario


def validar_senha(senha):
    if len(senha) < 6 or len(senha.encode()) > 72:
        raise RegraNegocio("A senha deve ter entre 6 e 72 caracteres.")


def validar_login_livre(login):
    validar_login(login)
    if dao.usuarios.buscar_por_login(login):
        raise RegraNegocio("Esse usuário já existe.")


def sugerir_login(vendedor):
    login = f"{sem_acentos(vendedor['nome']).lower().split()[0]}.{vendedor['matricula']}"
    return None if dao.usuarios.buscar_por_login(login) else login


def criar(login, senha, perfil, matricula_vendedor=None):
    validar_login_livre(login)
    validar_senha(senha)
    dao.usuarios.criar(login, gerar_hash(senha), perfil, matricula_vendedor)


def conferir_senha_atual(usuario, senha):
    if not senha_confere(usuario["login"], senha):
        raise RegraNegocio("Senha atual incorreta.")


def alterar_senha(cod_usuario, senha):
    validar_senha(senha)
    dao.usuarios.alterar_senha(cod_usuario, gerar_hash(senha))


def validar_troca_situacao(usuario, usuario_logado):
    if usuario["cod_usuario"] == usuario_logado["cod_usuario"]:
        raise RegraNegocio("Você não pode desativar o próprio usuário.")


def alternar_ativo(usuario, usuario_logado):
    validar_troca_situacao(usuario, usuario_logado)
    dao.usuarios.definir_ativo(usuario["cod_usuario"], not usuario["ativo"])
