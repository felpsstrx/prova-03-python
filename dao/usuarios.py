from dao.conexao import consultar, consultar_um, executar

SELECT_USUARIO = """
    SELECT u.cod_usuario, u.login, u.perfil, u.ativo, u.criado_em,
           u.matricula_vendedor, vd.nome AS nome_vendedor
    FROM usuario u
    LEFT JOIN vendedor vd ON vd.matricula = u.matricula_vendedor
"""


def existe_admin():
    return consultar_um("SELECT 1 FROM usuario WHERE perfil = 'admin' AND ativo") is not None


def buscar_por_login(login):
    return consultar_um(SELECT_USUARIO + " WHERE u.login = %s", (login,))


def buscar_senha_hash(login):
    usuario = consultar_um("SELECT senha_hash FROM usuario WHERE login = %s", (login,))
    return usuario["senha_hash"] if usuario else None


def listar():
    return consultar(SELECT_USUARIO + " ORDER BY u.perfil, u.login")


def vendedores_sem_acesso():
    return consultar("""
        SELECT vd.matricula, vd.nome, f.nome AS filial
        FROM vendedor vd
        JOIN filial f ON f.cod_filial = vd.cod_filial
        WHERE NOT EXISTS (SELECT 1 FROM usuario u WHERE u.matricula_vendedor = vd.matricula)
        ORDER BY vd.nome
    """)


def criar(login, senha_hash, perfil, matricula_vendedor=None):
    executar("""
        INSERT INTO usuario (login, senha_hash, perfil, matricula_vendedor)
        VALUES (%s, %s, %s, %s)
    """, (login, senha_hash, perfil, matricula_vendedor))


def alterar_senha(cod_usuario, senha_hash):
    executar("UPDATE usuario SET senha_hash = %s WHERE cod_usuario = %s", (senha_hash, cod_usuario))


def definir_ativo(cod_usuario, ativo):
    executar("UPDATE usuario SET ativo = %s WHERE cod_usuario = %s", (ativo, cod_usuario))
