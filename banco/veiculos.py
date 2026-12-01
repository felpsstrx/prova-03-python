from banco.conexao import conectar


def inserir(veiculo):
    sql = """
        INSERT INTO veiculo (chassi, placa, cor, ano_fabricacao, ano_modelo, quilometragem,
                             situacao, preco_venda, cod_modelo, cod_filial, usuario_id)
        VALUES (%(chassi)s, %(placa)s, %(cor)s, %(ano_fabricacao)s, %(ano_modelo)s,
                %(quilometragem)s, %(situacao)s, %(preco_venda)s, %(cod_modelo)s,
                %(cod_filial)s, %(usuario_id)s)
    """
    with conectar() as conn:
        conn.execute(sql, veiculo)


def buscar(usuario_id, termo=""):
    # com o termo vazio, o LIKE '%%' pega todos os veículos do usuário
    sql = """
        SELECT v.*, ma.nome AS marca, mo.nome AS modelo, f.nome AS filial
        FROM veiculo v
        INNER JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
        INNER JOIN marca ma ON ma.cod_marca = mo.cod_marca
        INNER JOIN filial f ON f.cod_filial = v.cod_filial
        WHERE v.usuario_id = %s AND (LOWER(ma.nome) LIKE %s OR LOWER(mo.nome) LIKE %s)
        ORDER BY ma.nome, mo.nome, v.preco_venda
    """
    padrao = "%" + termo.lower() + "%"
    with conectar() as conn:
        return conn.execute(sql, (usuario_id, padrao, padrao)).fetchall()


def buscar_por_chassi(chassi, usuario_id):
    sql = "SELECT * FROM veiculo WHERE chassi = %s AND usuario_id = %s"
    with conectar() as conn:
        return conn.execute(sql, (chassi, usuario_id)).fetchone()


def atualizar(veiculo):
    sql = """
        UPDATE veiculo
        SET cor = %(cor)s, quilometragem = %(quilometragem)s, preco_venda = %(preco_venda)s
        WHERE chassi = %(chassi)s AND usuario_id = %(usuario_id)s
    """
    with conectar() as conn:
        conn.execute(sql, veiculo)


def excluir(chassi, usuario_id):
    sql = "DELETE FROM veiculo WHERE chassi = %s AND usuario_id = %s"
    with conectar() as conn:
        conn.execute(sql, (chassi, usuario_id))
