import os
from contextlib import contextmanager

import psycopg
from psycopg import errors
from psycopg.rows import dict_row

from erros import ErroBanco, RegistroDuplicado

CONFIG = {
    "host": os.getenv("AUTOMAX_HOST", "localhost"),
    "port": int(os.getenv("AUTOMAX_PORTA", "5433")),
    "dbname": os.getenv("AUTOMAX_BANCO", "automax"),
    "user": os.getenv("AUTOMAX_USUARIO", "postgres"),
    "password": os.getenv("AUTOMAX_SENHA", "postgres"),
    "connect_timeout": 5,
    "options": "-c timezone=America/Maceio",
}


@contextmanager
def conectar():
    try:
        with psycopg.connect(**CONFIG, row_factory=dict_row) as conn:
            yield conn
    except errors.UniqueViolation:
        raise RegistroDuplicado("Já existe um registro com esses dados.") from None
    except errors.ForeignKeyViolation:
        raise ErroBanco("Operação não permitida: o registro está ligado a outros dados.") from None
    except errors.CheckViolation:
        raise ErroBanco("Operação não permitida: os dados não atendem às regras do banco.") from None
    except errors.UndefinedTable:
        raise ErroBanco("As tabelas do sistema não foram encontradas. Rode: python criar_banco.py") from None
    except psycopg.OperationalError:
        endereco = f"{CONFIG['host']}:{CONFIG['port']}"
        raise ErroBanco(f"Não foi possível conectar ao banco {CONFIG['dbname']} em {endereco}. "
                        "Verifique se o PostgreSQL está rodando (docker compose up -d).") from None
    except psycopg.Error as erro:
        raise ErroBanco(f"Erro no banco de dados: {erro.diag.message_primary or erro}") from None


def consultar(sql, parametros=None):
    with conectar() as conn:
        return conn.execute(sql, parametros).fetchall()


def consultar_um(sql, parametros=None):
    with conectar() as conn:
        return conn.execute(sql, parametros).fetchone()


def executar(sql, parametros=None):
    with conectar() as conn:
        return conn.execute(sql, parametros).rowcount
