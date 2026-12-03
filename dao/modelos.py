from dao.conexao import consultar, executar


def listar():
    return consultar("""
        SELECT mo.cod_modelo, mo.nome, mo.categoria, mo.motorizacao, mo.tipo_combustivel,
               mo.cod_marca, ma.nome AS marca,
               (SELECT COUNT(*) FROM veiculo v WHERE v.cod_modelo = mo.cod_modelo) AS veiculos
        FROM modelo mo
        JOIN marca ma ON ma.cod_marca = mo.cod_marca
        ORDER BY ma.nome, mo.nome
    """)


def inserir(modelo):
    executar("""
        INSERT INTO modelo (nome, categoria, motorizacao, tipo_combustivel, cod_marca)
        VALUES (%(nome)s, %(categoria)s, %(motorizacao)s, %(tipo_combustivel)s, %(cod_marca)s)
    """, modelo)


def atualizar(cod_modelo, modelo):
    executar("""
        UPDATE modelo
        SET nome = %(nome)s, categoria = %(categoria)s, motorizacao = %(motorizacao)s,
            tipo_combustivel = %(tipo_combustivel)s, cod_marca = %(cod_marca)s
        WHERE cod_modelo = %(cod_modelo)s
    """, {**modelo, "cod_modelo": cod_modelo})


def excluir(cod_modelo):
    executar("DELETE FROM modelo WHERE cod_modelo = %s", (cod_modelo,))
