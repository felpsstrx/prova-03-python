from banco.conexao import conectar


def inserir(nome, email, senha_hash):
    sql = "INSERT INTO usuarios (nome, email, senha_hash) VALUES (%s, %s, %s)"
    with conectar() as conn:
        conn.execute(sql, (nome, email, senha_hash))


def buscar_por_email(email):
    sql = "SELECT id, nome, email, senha_hash FROM usuarios WHERE email = %s"
    with conectar() as conn:
        return conn.execute(sql, (email,)).fetchone()
