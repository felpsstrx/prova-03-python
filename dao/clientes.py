import re

from dao.conexao import consultar, consultar_um, executar

SELECT_CLIENTE = """
    SELECT c.cpf, c.nome, c.data_nascimento, c.telefone, c.email, c.endereco,
           (SELECT COUNT(*) FROM venda ve WHERE ve.cpf_cliente = c.cpf) AS compras,
           (SELECT COUNT(*) FROM test_drive td WHERE td.cpf_cliente = c.cpf) AS test_drives
    FROM cliente c
"""


def listar(termo=""):
    digitos = re.sub(r"\D", "", termo)
    return consultar(SELECT_CLIENTE + """
        WHERE c.nome ILIKE %(nome)s OR c.cpf LIKE %(cpf)s
        ORDER BY c.nome
    """, {"nome": f"%{termo}%", "cpf": f"%{digitos}%" if digitos else None})


def buscar(cpf):
    return consultar_um(SELECT_CLIENTE + " WHERE c.cpf = %s", (cpf,))


def inserir(cliente):
    executar("""
        INSERT INTO cliente (cpf, nome, data_nascimento, telefone, email, endereco)
        VALUES (%(cpf)s, %(nome)s, %(data_nascimento)s, %(telefone)s, %(email)s, %(endereco)s)
    """, cliente)


def atualizar(cpf, cliente):
    executar("""
        UPDATE cliente
        SET nome = %(nome)s, data_nascimento = %(data_nascimento)s, telefone = %(telefone)s,
            email = %(email)s, endereco = %(endereco)s
        WHERE cpf = %(cpf)s
    """, {**cliente, "cpf": cpf})


def excluir(cpf):
    executar("DELETE FROM cliente WHERE cpf = %s", (cpf,))
