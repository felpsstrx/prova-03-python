from pathlib import Path

import psycopg
from psycopg import sql

from dao.conexao import CONFIG, conectar

PASTA_SQL = Path(__file__).parent / "sql"
SCRIPTS = [PASTA_SQL / "01_schema.sql", PASTA_SQL / "02_dados.sql"]


def criar_database():
    with psycopg.connect(**{**CONFIG, "dbname": "postgres"}, autocommit=True) as conn:
        existe = conn.execute("SELECT 1 FROM pg_database WHERE datname = %s", (CONFIG["dbname"],)).fetchone()
        if not existe:
            conn.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(CONFIG["dbname"])))
            print(f"Banco {CONFIG['dbname']} criado.")


def main():
    print(f"Banco: {CONFIG['dbname']} em {CONFIG['host']}:{CONFIG['port']}")
    resposta = input("As tabelas serão apagadas e recriadas com os dados de exemplo. Continuar? (s/n): ")
    if resposta.strip().lower() != "s":
        print("Nada foi alterado.")
        return
    criar_database()
    with conectar() as conn:
        for script in SCRIPTS:
            conn.execute(script.read_text(encoding="utf-8"))
    print("Tabelas, views e dados de exemplo criados.")
    print("Rode python main.py. No primeiro acesso o sistema pede para criar o administrador.")


if __name__ == "__main__":
    main()
