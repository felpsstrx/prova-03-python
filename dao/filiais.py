from dao.conexao import consultar, executar


def listar():
    return consultar("""
        SELECT f.cod_filial, f.nome, f.endereco, f.cidade, f.telefone,
               (SELECT COUNT(*) FROM veiculo v WHERE v.cod_filial = f.cod_filial) AS veiculos,
               (SELECT COUNT(*) FROM veiculo v
                 WHERE v.cod_filial = f.cod_filial
                   AND NOT EXISTS (SELECT 1 FROM item_venda iv WHERE iv.chassi = v.chassi)) AS estoque,
               (SELECT COUNT(*) FROM vendedor vd WHERE vd.cod_filial = f.cod_filial) AS vendedores
        FROM filial f
        ORDER BY f.nome
    """)


def inserir(filial):
    executar("""
        INSERT INTO filial (nome, endereco, cidade, telefone)
        VALUES (%(nome)s, %(endereco)s, %(cidade)s, %(telefone)s)
    """, filial)


def atualizar(cod_filial, filial):
    executar("""
        UPDATE filial
        SET nome = %(nome)s, endereco = %(endereco)s, cidade = %(cidade)s, telefone = %(telefone)s
        WHERE cod_filial = %(cod_filial)s
    """, {**filial, "cod_filial": cod_filial})


def excluir(cod_filial):
    executar("DELETE FROM filial WHERE cod_filial = %s", (cod_filial,))
