import bcrypt
import psycopg

import banco.usuarios
from telas.veiculos import menu_veiculos


def menu_principal():
    while True:
        print("\n=== Menu ===")
        print("1 - Login")
        print("2 - Cadastrar usuário")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        try:
            if opcao == "1":
                tela_login()
            elif opcao == "2":
                tela_cadastro()
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except psycopg.Error as e:
            print(f"Erro no banco de dados: {e}")


def tela_cadastro():
    print("\n--- Cadastro ---")
    nome = input("Nome: ").strip()
    email = input("Email: ").strip().lower()
    senha = input("Senha: ")

    if not nome or not email or not senha:
        print("Preencha todos os campos.")
        return
    if "@" not in email:
        print("Email inválido.")
        return
    if len(senha) < 6:
        print("A senha precisa ter pelo menos 6 caracteres.")
        return
    if banco.usuarios.buscar_por_email(email) is not None:
        print("Já existe um usuário com esse email.")
        return

    senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()
    banco.usuarios.inserir(nome, email, senha_hash)
    print("Usuário cadastrado com sucesso.")


def tela_login():
    print("\n--- Login ---")
    email = input("Email: ").strip().lower()
    senha = input("Senha: ")

    usuario = banco.usuarios.buscar_por_email(email)
    if usuario is None or not bcrypt.checkpw(senha.encode(), usuario["senha_hash"].encode()):
        print("Email ou senha inválidos.")
        return

    print(f"\nBem-vindo, {usuario['nome']}!")
    menu_veiculos(usuario["id"])
