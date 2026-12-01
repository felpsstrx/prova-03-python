import psycopg

import banco.catalogo
import banco.veiculos


def menu_veiculos(usuario_id):
    while True:
        print("\n=== Veículos ===")
        print("1 - Cadastrar veículo")
        print("2 - Listar meus veículos")
        print("3 - Buscar por marca ou modelo")
        print("4 - Atualizar veículo")
        print("5 - Excluir veículo")
        print("0 - Logout")
        opcao = input("Escolha: ").strip()

        try:
            if opcao == "1":
                tela_cadastrar(usuario_id)
            elif opcao == "2":
                mostrar_veiculos(banco.veiculos.buscar(usuario_id))
            elif opcao == "3":
                termo = input("Marca ou modelo: ").strip()
                mostrar_veiculos(banco.veiculos.buscar(usuario_id, termo))
            elif opcao == "4":
                tela_atualizar(usuario_id)
            elif opcao == "5":
                tela_excluir(usuario_id)
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except ValueError:
            print("Valor numérico inválido.")
        except psycopg.Error as e:
            print(f"Erro no banco de dados: {e}")


def tela_cadastrar(usuario_id):
    print("\n--- Cadastrar veículo ---")

    print("Modelos:")
    for m in banco.catalogo.listar_modelos():
        print(f"{m['cod_modelo']} - {m['marca']} {m['nome']}")
    cod_modelo = int(input("Código do modelo: "))

    print("Filiais:")
    for f in banco.catalogo.listar_filiais():
        print(f"{f['cod_filial']} - {f['nome']} ({f['cidade']})")
    cod_filial = int(input("Código da filial: "))

    # "x or y": se a resposta vier vazia, usa o valor da direita
    veiculo = {
        "usuario_id": usuario_id,
        "cod_modelo": cod_modelo,
        "cod_filial": cod_filial,
        "chassi": input("Chassi (17 caracteres): ").strip().upper(),
        "placa": input("Placa (opcional): ").strip().upper() or None,
        "cor": input("Cor: ").strip(),
        "ano_fabricacao": int(input("Ano de fabricação: ")),
        "ano_modelo": int(input("Ano do modelo: ")),
        "quilometragem": int(input("Quilometragem (opcional): ").strip() or 0),
        "situacao": input("Situação - novo ou seminovo (opcional): ").strip().lower() or None,
        "preco_venda": float(input("Preço de venda (opcional): ").strip().replace(",", ".") or 0),
    }

    if not dados_validos(veiculo):
        return

    try:
        banco.veiculos.inserir(veiculo)
        print("Veículo cadastrado com sucesso.")
    except psycopg.Error:
        print("Não foi possível salvar. Verifique se o chassi ou a placa já existem "
              "e se os códigos de modelo e filial estão certos.")


def tela_atualizar(usuario_id):
    chassi = input("Chassi do veículo: ").strip().upper()
    veiculo = banco.veiculos.buscar_por_chassi(chassi, usuario_id)
    if veiculo is None:
        print("Veículo não encontrado.")
        return

    print(f"Cor atual: {veiculo['cor']}")
    print(f"Quilometragem atual: {veiculo['quilometragem']}")
    print(f"Preço atual: R$ {veiculo['preco_venda']:.2f}")
    print("Deixe em branco para manter o valor atual.")

    veiculo["cor"] = input("Nova cor: ").strip() or veiculo["cor"]
    veiculo["quilometragem"] = int(input("Nova quilometragem: ").strip() or veiculo["quilometragem"])
    veiculo["preco_venda"] = float(input("Novo preço de venda: ").strip().replace(",", ".")
                                   or veiculo["preco_venda"])

    if not dados_validos(veiculo):
        return

    banco.veiculos.atualizar(veiculo)
    print("Veículo atualizado com sucesso.")


def tela_excluir(usuario_id):
    chassi = input("Chassi do veículo: ").strip().upper()
    if banco.veiculos.buscar_por_chassi(chassi, usuario_id) is None:
        print("Veículo não encontrado.")
        return

    confirmacao = input(f"Confirma a exclusão do veículo {chassi}? (s/n): ").strip()
    if confirmacao.lower() != "s":
        print("Exclusão cancelada.")
        return

    banco.veiculos.excluir(chassi, usuario_id)
    print("Veículo excluído com sucesso.")


def dados_validos(v):
    if len(v["chassi"]) != 17:
        print("O chassi deve ter 17 caracteres.")
        return False
    if v["placa"] is not None and len(v["placa"]) != 7:
        print("A placa deve ter 7 caracteres.")
        return False
    if v["situacao"] not in (None, "novo", "seminovo"):
        print("A situação deve ser novo ou seminovo.")
        return False
    if v["ano_modelo"] < v["ano_fabricacao"]:
        print("O ano do modelo não pode ser menor que o ano de fabricação.")
        return False
    if v["quilometragem"] < 0:
        print("A quilometragem não pode ser negativa.")
        return False
    if v["preco_venda"] < 0:
        print("O preço não pode ser negativo.")
        return False
    return True


def mostrar_veiculos(veiculos):
    if not veiculos:
        print("Nenhum veículo encontrado.")
        return

    for v in veiculos:
        print(f"{v['chassi']} | {v['marca']} {v['modelo']} | {v['cor']} | "
              f"{v['ano_fabricacao']}/{v['ano_modelo']} | {v['quilometragem']} km | "
              f"{v['situacao'] or '-'} | R$ {v['preco_venda']:.2f} | {v['filial']} | "
              f"Placa: {v['placa'] or '-'}")
