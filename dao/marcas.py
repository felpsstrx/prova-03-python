from dao.conexao import consultar, consultar_um, executar


def listar():
    return consultar("""
        SELECT ma.cod_marca, ma.nome, ma.pais_origem,
               (SELECT COUNT(*) FROM modelo mo WHERE mo.cod_marca = ma.cod_marca) AS modelos
        FROM marca ma
        ORDER BY ma.nome
    """)


def buscar_por_nome(nome):
    return consultar_um("SELECT * FROM marca WHERE LOWER(nome) = LOWER(%s)", (nome,))


def inserir(marca):
    executar("INSERT INTO marca (nome, pais_origem) VALUES (%(nome)s, %(pais_origem)s)", marca)


def atualizar(cod_marca, marca):
    executar("""
        UPDATE marca SET nome = %(nome)s, pais_origem = %(pais_origem)s
        WHERE cod_marca = %(cod_marca)s
    """, {**marca, "cod_marca": cod_marca})


def excluir(cod_marca):
    executar("DELETE FROM marca WHERE cod_marca = %s", (cod_marca,))
