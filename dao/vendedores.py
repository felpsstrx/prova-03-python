from dao.conexao import consultar, consultar_um, executar

SELECT_VENDEDOR = """
    SELECT vd.matricula, vd.nome, vd.cpf, vd.data_admissao, vd.salario,
           vd.percentual_comissao, vd.cod_filial, f.nome AS filial, u.login,
           (SELECT COUNT(*) FROM venda ve WHERE ve.matricula_vendedor = vd.matricula) AS vendas
    FROM vendedor vd
    JOIN filial f ON f.cod_filial = vd.cod_filial
    LEFT JOIN usuario u ON u.matricula_vendedor = vd.matricula
"""


def listar():
    return consultar(SELECT_VENDEDOR + " ORDER BY vd.nome")


def buscar(matricula):
    return consultar_um(SELECT_VENDEDOR + " WHERE vd.matricula = %s", (matricula,))


def cpf_em_uso(cpf):
    return consultar_um("SELECT 1 FROM vendedor WHERE cpf = %s", (cpf,)) is not None


def proxima_matricula():
    return consultar_um("SELECT COALESCE(MAX(matricula), 1000) + 1 AS proxima FROM vendedor")["proxima"]


def inserir(vendedor):
    executar("""
        INSERT INTO vendedor (matricula, nome, cpf, data_admissao, salario,
                              percentual_comissao, cod_filial)
        VALUES (%(matricula)s, %(nome)s, %(cpf)s, %(data_admissao)s, %(salario)s,
                %(percentual_comissao)s, %(cod_filial)s)
    """, vendedor)


def atualizar(matricula, vendedor):
    executar("""
        UPDATE vendedor
        SET nome = %(nome)s, salario = %(salario)s,
            percentual_comissao = %(percentual_comissao)s, cod_filial = %(cod_filial)s
        WHERE matricula = %(matricula)s
    """, {**vendedor, "matricula": matricula})


def excluir(matricula):
    executar("DELETE FROM vendedor WHERE matricula = %s", (matricula,))
