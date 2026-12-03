from dao.conexao import consultar, consultar_um


def painel(hoje):
    return consultar_um("""
        SELECT
          (SELECT COUNT(*) FROM vw_estoque_disponivel) AS estoque_qtd,
          (SELECT COALESCE(SUM(preco_venda), 0) FROM vw_estoque_disponivel) AS estoque_valor,
          (SELECT COUNT(*) FROM item_venda) AS vendidos,
          (SELECT COUNT(*) FROM venda
            WHERE date_trunc('month', data_venda) = date_trunc('month', %(hoje)s::date)) AS vendas_mes,
          (SELECT COALESCE(SUM(valor_total), 0) FROM venda
            WHERE date_trunc('month', data_venda) = date_trunc('month', %(hoje)s::date)) AS faturamento_mes,
          (SELECT COALESCE(SUM(valor_total), 0) FROM venda) AS faturamento_total,
          (SELECT COALESCE(ROUND(AVG(valor_total), 2), 0) FROM venda) AS ticket_medio,
          (SELECT COUNT(*) FROM cliente) AS clientes,
          (SELECT COUNT(*) FROM test_drive WHERE data_test_drive >= %(hoje)s) AS test_drives_agendados
    """, {"hoje": hoje})


def estoque_por_filial():
    return consultar("""
        SELECT filial,
               COUNT(*) AS qtd,
               COUNT(*) FILTER (WHERE situacao = 'novo') AS novos,
               COUNT(*) FILTER (WHERE situacao = 'seminovo') AS seminovos,
               SUM(preco_venda) AS valor_total
        FROM vw_estoque_disponivel
        GROUP BY filial
        ORDER BY filial
    """)


def comissoes():
    return consultar("SELECT * FROM vw_comissao_vendedor ORDER BY total_vendido DESC, vendedor")


def comissao(matricula):
    return consultar_um("""
        SELECT c.*, vd.percentual_comissao, f.nome AS filial
        FROM vw_comissao_vendedor c
        JOIN vendedor vd ON vd.matricula = c.matricula
        JOIN filial f ON f.cod_filial = vd.cod_filial
        WHERE c.matricula = %s
    """, (matricula,))


def vendas_por_mes():
    return consultar("""
        SELECT date_trunc('month', data_venda)::date AS mes,
               COUNT(*) AS qtd,
               SUM(desconto) AS descontos,
               SUM(valor_total) AS total
        FROM venda
        GROUP BY 1
        ORDER BY 1 DESC
    """)


def vendas_por_filial():
    return consultar("""
        SELECT f.nome AS filial,
               COUNT(ve.num_venda) AS qtd,
               COALESCE(SUM(ve.valor_total), 0) AS total
        FROM filial f
        LEFT JOIN vendedor vd ON vd.cod_filial = f.cod_filial
        LEFT JOIN venda ve ON ve.matricula_vendedor = vd.matricula
        GROUP BY f.cod_filial, f.nome
        ORDER BY total DESC, f.nome
    """)


def modelos_mais_vendidos():
    return consultar("""
        SELECT ma.nome AS marca, mo.nome AS modelo,
               COUNT(*) AS qtd,
               SUM(iv.valor_negociado) AS total
        FROM item_venda iv
        JOIN veiculo v ON v.chassi = iv.chassi
        JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
        JOIN marca ma ON ma.cod_marca = mo.cod_marca
        GROUP BY ma.nome, mo.nome
        ORDER BY qtd DESC, total DESC
    """)


def conversao_test_drives(hoje):
    return consultar("""
        SELECT td.data_test_drive, c.nome AS cliente, ma.nome AS marca, mo.nome AS modelo,
               ve.num_venda, ve.data_venda
        FROM test_drive td
        JOIN cliente c ON c.cpf = td.cpf_cliente
        JOIN veiculo v ON v.chassi = td.chassi
        JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
        JOIN marca ma ON ma.cod_marca = mo.cod_marca
        LEFT JOIN item_venda iv ON iv.chassi = td.chassi
        LEFT JOIN venda ve ON ve.num_venda = iv.num_venda AND ve.cpf_cliente = td.cpf_cliente
        WHERE td.data_test_drive <= %s
        ORDER BY td.data_test_drive
    """, (hoje,))


def financiamentos():
    return consultar("""
        SELECT fi.num_venda, ve.data_venda, c.nome AS cliente, fi.banco, ve.valor_total,
               fi.valor_entrada, fi.num_parcelas, fi.valor_parcela, fi.taxa_juros
        FROM financiamento fi
        JOIN venda ve ON ve.num_venda = fi.num_venda
        JOIN cliente c ON c.cpf = ve.cpf_cliente
        ORDER BY ve.data_venda DESC
    """)
