from dao.conexao import consultar, consultar_um, executar

SELECT_VEICULO = """
    SELECT v.chassi, v.placa, v.cor, v.ano_fabricacao, v.ano_modelo, v.quilometragem,
           v.situacao, v.preco_venda, v.cod_modelo, v.cod_filial,
           ma.nome AS marca, mo.nome AS modelo, mo.categoria, mo.motorizacao,
           mo.tipo_combustivel, f.nome AS filial, iv.num_venda, iv.valor_negociado,
           (SELECT COUNT(*) FROM test_drive td WHERE td.chassi = v.chassi) AS test_drives
    FROM veiculo v
    JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
    JOIN marca ma ON ma.cod_marca = mo.cod_marca
    JOIN filial f ON f.cod_filial = v.cod_filial
    LEFT JOIN item_venda iv ON iv.chassi = v.chassi
"""


def estoque(termo="", filial="", situacao=None, preco_maximo=None):
    return consultar("""
        SELECT * FROM vw_estoque_disponivel
        WHERE (marca ILIKE %(termo)s OR modelo ILIKE %(termo)s OR cor ILIKE %(termo)s)
          AND filial ILIKE %(filial)s
          AND (%(situacao)s::text IS NULL OR situacao = %(situacao)s)
          AND (%(preco)s::numeric IS NULL OR preco_venda <= %(preco)s)
        ORDER BY marca, modelo, preco_venda
    """, {"termo": f"%{termo}%", "filial": f"%{filial}%",
          "situacao": situacao, "preco": preco_maximo})


def listar(termo="", apenas_disponiveis=False):
    sql = SELECT_VEICULO + """
        WHERE (v.chassi ILIKE %(termo)s OR v.placa ILIKE %(termo)s
               OR ma.nome ILIKE %(termo)s OR mo.nome ILIKE %(termo)s)
    """
    if apenas_disponiveis:
        sql += " AND iv.chassi IS NULL"
    sql += " ORDER BY ma.nome, mo.nome, v.preco_venda"
    return consultar(sql, {"termo": f"%{termo}%"})


def buscar(chassi):
    return consultar_um(SELECT_VEICULO + " WHERE v.chassi = %s", (chassi,))


def placa_em_uso(placa, ignorar_chassi=None):
    return consultar_um(
        "SELECT 1 FROM veiculo WHERE placa = %s AND chassi IS DISTINCT FROM %s",
        (placa, ignorar_chassi),
    ) is not None


def inserir(veiculo):
    executar("""
        INSERT INTO veiculo (chassi, placa, cor, ano_fabricacao, ano_modelo, quilometragem,
                             situacao, preco_venda, cod_modelo, cod_filial)
        VALUES (%(chassi)s, %(placa)s, %(cor)s, %(ano_fabricacao)s, %(ano_modelo)s,
                %(quilometragem)s, %(situacao)s, %(preco_venda)s, %(cod_modelo)s, %(cod_filial)s)
    """, veiculo)


def atualizar(chassi, veiculo):
    executar("""
        UPDATE veiculo
        SET placa = %(placa)s, cor = %(cor)s, ano_fabricacao = %(ano_fabricacao)s,
            ano_modelo = %(ano_modelo)s, quilometragem = %(quilometragem)s,
            situacao = %(situacao)s, preco_venda = %(preco_venda)s,
            cod_modelo = %(cod_modelo)s, cod_filial = %(cod_filial)s
        WHERE chassi = %(chassi)s
    """, {**veiculo, "chassi": chassi})


def excluir(chassi):
    executar("DELETE FROM veiculo WHERE chassi = %s", (chassi,))
