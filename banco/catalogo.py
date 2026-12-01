from banco.conexao import conectar


def listar_modelos():
    sql = """
        SELECT mo.cod_modelo, mo.nome, ma.nome AS marca
        FROM modelo mo
        INNER JOIN marca ma ON ma.cod_marca = mo.cod_marca
        ORDER BY ma.nome, mo.nome
    """
    with conectar() as conn:
        return conn.execute(sql).fetchall()


def listar_filiais():
    sql = "SELECT cod_filial, nome, cidade FROM filial ORDER BY nome"
    with conectar() as conn:
        return conn.execute(sql).fetchall()
