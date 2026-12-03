from dao.conexao import conectar, consultar, consultar_um

SELECT_VENDA = """
    SELECT ve.num_venda, ve.data_venda, ve.valor_total, ve.desconto, ve.forma_pagamento,
           ve.cpf_cliente, c.nome AS cliente, ve.matricula_vendedor, vd.nome AS vendedor,
           f.nome AS filial,
           (SELECT COUNT(*) FROM item_venda iv WHERE iv.num_venda = ve.num_venda) AS qtd_veiculos
    FROM venda ve
    JOIN cliente c ON c.cpf = ve.cpf_cliente
    JOIN vendedor vd ON vd.matricula = ve.matricula_vendedor
    JOIN filial f ON f.cod_filial = vd.cod_filial
"""


def registrar(venda, itens, financiamento=None):
    with conectar() as conn:
        num_venda = conn.execute("""
            INSERT INTO venda (data_venda, valor_total, desconto, forma_pagamento,
                               cpf_cliente, matricula_vendedor)
            VALUES (%(data_venda)s, %(valor_total)s, %(desconto)s, %(forma_pagamento)s,
                    %(cpf_cliente)s, %(matricula_vendedor)s)
            RETURNING num_venda
        """, venda).fetchone()["num_venda"]
        for item in itens:
            conn.execute(
                "INSERT INTO item_venda (chassi, num_venda, valor_negociado) VALUES (%s, %s, %s)",
                (item["chassi"], num_venda, item["valor_negociado"]),
            )
        if financiamento:
            conn.execute("""
                INSERT INTO financiamento (banco, num_parcelas, valor_parcela, taxa_juros,
                                           valor_entrada, num_venda)
                VALUES (%(banco)s, %(num_parcelas)s, %(valor_parcela)s, %(taxa_juros)s,
                        %(valor_entrada)s, %(num_venda)s)
            """, {**financiamento, "num_venda": num_venda})
    return num_venda


def listar(inicio=None, fim=None, matricula=None, cpf=None):
    return consultar(SELECT_VENDA + """
        WHERE (%(inicio)s::date IS NULL OR ve.data_venda >= %(inicio)s)
          AND (%(fim)s::date IS NULL OR ve.data_venda <= %(fim)s)
          AND (%(matricula)s::int IS NULL OR ve.matricula_vendedor = %(matricula)s)
          AND (%(cpf)s::text IS NULL OR ve.cpf_cliente = %(cpf)s)
        ORDER BY ve.data_venda DESC, ve.num_venda DESC
    """, {"inicio": inicio, "fim": fim, "matricula": matricula, "cpf": cpf})


def buscar(num_venda):
    return consultar_um(SELECT_VENDA + " WHERE ve.num_venda = %s", (num_venda,))


def itens(num_venda):
    return consultar("""
        SELECT iv.chassi, iv.valor_negociado, v.preco_venda, v.cor, v.ano_modelo,
               ma.nome AS marca, mo.nome AS modelo
        FROM item_venda iv
        JOIN veiculo v ON v.chassi = iv.chassi
        JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
        JOIN marca ma ON ma.cod_marca = mo.cod_marca
        WHERE iv.num_venda = %s
        ORDER BY ma.nome, mo.nome
    """, (num_venda,))


def financiamento(num_venda):
    return consultar_um("SELECT * FROM financiamento WHERE num_venda = %s", (num_venda,))


def cancelar(num_venda):
    with conectar() as conn:
        conn.execute("DELETE FROM financiamento WHERE num_venda = %s", (num_venda,))
        conn.execute("DELETE FROM item_venda WHERE num_venda = %s", (num_venda,))
        conn.execute("DELETE FROM venda WHERE num_venda = %s", (num_venda,))
