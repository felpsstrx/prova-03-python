from dao.conexao import consultar, consultar_um, executar

SELECT_TEST_DRIVE = """
    SELECT td.cod_test_drive, td.data_test_drive, td.hora, td.duracao_min,
           td.cpf_cliente, c.nome AS cliente, c.telefone, td.chassi,
           ma.nome AS marca, mo.nome AS modelo, f.nome AS filial
    FROM test_drive td
    JOIN cliente c ON c.cpf = td.cpf_cliente
    JOIN veiculo v ON v.chassi = td.chassi
    JOIN modelo mo ON mo.cod_modelo = v.cod_modelo
    JOIN marca ma ON ma.cod_marca = mo.cod_marca
    JOIN filial f ON f.cod_filial = v.cod_filial
"""


def listar(cpf=None, chassi=None):
    return consultar(SELECT_TEST_DRIVE + """
        WHERE (%(cpf)s::text IS NULL OR td.cpf_cliente = %(cpf)s)
          AND (%(chassi)s::text IS NULL OR td.chassi = %(chassi)s)
        ORDER BY td.data_test_drive DESC, td.hora DESC
    """, {"cpf": cpf, "chassi": chassi})


def listar_a_partir_de(data):
    return consultar(SELECT_TEST_DRIVE + """
        WHERE td.data_test_drive >= %s
        ORDER BY td.data_test_drive, td.hora
    """, (data,))


def conflitos(data, inicio, fim, chassi, cpf):
    return consultar(SELECT_TEST_DRIVE + """
        WHERE td.data_test_drive = %(data)s
          AND (td.chassi = %(chassi)s OR td.cpf_cliente = %(cpf)s)
          AND td.hora < %(fim)s
          AND td.hora + make_interval(mins => td.duracao_min) > %(inicio)s
        ORDER BY td.hora
    """, {"data": data, "inicio": inicio, "fim": fim, "chassi": chassi, "cpf": cpf})


def agendar(test_drive):
    return consultar_um("""
        INSERT INTO test_drive (data_test_drive, hora, duracao_min, cpf_cliente, chassi)
        VALUES (%(data_test_drive)s, %(hora)s, %(duracao_min)s, %(cpf_cliente)s, %(chassi)s)
        RETURNING cod_test_drive
    """, test_drive)["cod_test_drive"]


def excluir(cod_test_drive):
    executar("DELETE FROM test_drive WHERE cod_test_drive = %s", (cod_test_drive,))
