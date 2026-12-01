import psycopg
from psycopg.rows import dict_row

HOST = "localhost"
PORTA = 5433
NOME_BANCO = "automax"
USUARIO = "postgres"
SENHA = "postgres"


def conectar():
    # dict_row: cada linha do resultado vem como dicionário, ex.: linha["nome"]
    return psycopg.connect(
        host=HOST,
        port=PORTA,
        dbname=NOME_BANCO,
        user=USUARIO,
        password=SENHA,
        row_factory=dict_row,
    )
