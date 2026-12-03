import re
from datetime import datetime
from decimal import Decimal

from erros import ErroBanco, RegraNegocio


class Cancelado(Exception):
    pass


def texto(valor):
    return "-" if valor is None or valor == "" else str(valor)


def numero_br(valor):
    return f"{valor:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def inteiro_br(valor):
    return f"{valor:,}".replace(",", ".")


def moeda(valor):
    return "-" if valor is None else f"R$ {numero_br(valor)}"


def percentual(valor):
    return "-" if valor is None else f"{numero_br(valor)}%"


def data_br(valor):
    return valor.strftime("%d/%m/%Y") if valor else "-"


def hora_br(valor):
    return valor.strftime("%H:%M") if valor else "-"


def cpf_br(cpf):
    return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}" if cpf else "-"


def telefone_br(telefone):
    if not telefone:
        return "-"
    if len(telefone) == 11:
        return f"({telefone[:2]}) {telefone[2:7]}-{telefone[7:]}"
    if len(telefone) == 10:
        return f"({telefone[:2]}) {telefone[2:6]}-{telefone[6:]}"
    return telefone


def titulo(nome, traco="-"):
    print()
    print(nome)
    print(traco * len(nome))


def tabela(cabecalhos, linhas):
    if not linhas:
        print("Nenhum registro encontrado.")
        return
    direita = [c.startswith(">") for c in cabecalhos]
    cabecalhos = [c.lstrip(">") for c in cabecalhos]
    linhas = [[texto(valor) for valor in linha] for linha in linhas]
    larguras = [max(len(c), *(len(linha[i]) for linha in linhas)) for i, c in enumerate(cabecalhos)]

    def montar(celulas):
        partes = [c.rjust(w) if d else c.ljust(w) for c, w, d in zip(celulas, larguras, direita)]
        return "  ".join(partes).rstrip()

    print(montar(cabecalhos))
    print("  ".join("-" * w for w in larguras))
    for linha in linhas:
        print(montar(linha))


def ficha(pares):
    largura = max(len(rotulo) for rotulo, _ in pares) + 1
    for rotulo, valor in pares:
        print(f"{rotulo + ':':<{largura}} {texto(valor)}")


def menu(nome, opcoes, saida="Voltar"):
    while True:
        titulo(nome, "=")
        for numero, (rotulo, _) in enumerate(opcoes, 1):
            print(f"{numero:>2} - {rotulo}")
        print(f" 0 - {saida}")
        try:
            escolha = input("Opção: ").strip()
        except KeyboardInterrupt:
            print()
            return
        if escolha == "0":
            return
        if escolha.isdigit() and 1 <= int(escolha) <= len(opcoes):
            executar(opcoes[int(escolha) - 1][1])
        else:
            print("Opção inválida.")


def executar(acao):
    try:
        acao()
    except Cancelado as aviso:
        print(str(aviso) or "Operação cancelada.")
    except (RegraNegocio, ErroBanco) as erro:
        print(erro)
    except KeyboardInterrupt:
        print("\nOperação cancelada.")


def ler(rotulo, converter, obrigatorio=True, atual=None, exibir=str, validar=None):
    if atual is not None:
        rotulo = f"{rotulo} [{exibir(atual)}]"
    while True:
        entrada = input(f"{rotulo}: ").strip()
        if not entrada:
            if atual is not None or not obrigatorio:
                return atual
            print("Campo obrigatório.")
            continue
        try:
            valor = converter(entrada)
            if validar:
                validar(valor)
            return valor
        except ValueError as erro:
            print(erro)


def verificar_faixa(valor, minimo, maximo, exibir):
    if minimo is not None and valor < minimo:
        raise ValueError(f"O mínimo permitido é {exibir(minimo)}.")
    if maximo is not None and valor > maximo:
        raise ValueError(f"O máximo permitido é {exibir(maximo)}.")


def ler_texto(rotulo, maximo=100, ajustar=None, **opcoes):
    def converter(entrada):
        valor = " ".join(entrada.split())
        if ajustar:
            valor = ajustar(valor)
        if len(valor) > maximo:
            raise ValueError(f"Use no máximo {maximo} caracteres.")
        return valor

    return ler(rotulo, converter, **opcoes)


def ler_inteiro(rotulo, minimo=0, maximo=None, **opcoes):
    def converter(entrada):
        entrada = entrada.replace(".", "")
        if not re.fullmatch(r"\d+", entrada):
            raise ValueError("Digite um número inteiro.")
        numero = int(entrada)
        verificar_faixa(numero, minimo, maximo, str)
        return numero

    return ler(rotulo, converter, **opcoes)


def ler_valor(rotulo, minimo=Decimal("0"), maximo=None, **opcoes):
    def converter(entrada):
        entrada = entrada.replace("R$", "").replace(" ", "")
        if "," in entrada:
            entrada = entrada.replace(".", "").replace(",", ".")
        elif re.fullmatch(r"\d{1,3}(\.\d{3})+", entrada):
            entrada = entrada.replace(".", "")
        if not re.fullmatch(r"\d+(\.\d{1,2})?", entrada):
            raise ValueError("Digite um valor válido, por exemplo 1500,00.")
        valor = Decimal(entrada)
        verificar_faixa(valor, minimo, maximo, numero_br)
        return valor

    return ler(rotulo, converter, exibir=numero_br, **opcoes)


def ler_data(rotulo, minima=None, maxima=None, **opcoes):
    def converter(entrada):
        try:
            data = datetime.strptime(entrada, "%d/%m/%Y").date()
        except ValueError:
            raise ValueError("Data inválida. Use o formato dd/mm/aaaa.") from None
        if minima and data < minima:
            raise ValueError(f"A data não pode ser anterior a {data_br(minima)}.")
        if maxima and data > maxima:
            raise ValueError(f"A data não pode ser posterior a {data_br(maxima)}.")
        return data

    return ler(rotulo, converter, exibir=data_br, **opcoes)


def ler_hora(rotulo, minima=None, maxima=None, **opcoes):
    def converter(entrada):
        try:
            hora = datetime.strptime(entrada, "%H:%M").time()
        except ValueError:
            raise ValueError("Hora inválida. Use o formato hh:mm.") from None
        verificar_faixa(hora, minima, maxima, hora_br)
        return hora

    return ler(rotulo, converter, exibir=hora_br, **opcoes)


def ler_opcao(rotulo, escolhas, **opcoes):
    legenda = ", ".join(f"{numero}={escolha}" for numero, escolha in enumerate(escolhas, 1))

    def converter(entrada):
        if entrada.isdigit() and 1 <= int(entrada) <= len(escolhas):
            return escolhas[int(entrada) - 1]
        for escolha in escolhas:
            if escolha.lower() == entrada.lower():
                return escolha
        raise ValueError(f"Escolha uma das opções: {legenda}.")

    return ler(f"{rotulo} ({legenda})", converter, **opcoes)


def confirmar(pergunta):
    return input(f"{pergunta} (s/n): ").strip().lower() in ("s", "sim")


def ler_senha(rotulo="Senha"):
    # Senha visível de propósito, para a demonstração. Para esconder, troque input por getpass.getpass.
    return input(f"{rotulo}: ")


def escolher(itens, cabecalhos, colunas):
    if not itens:
        raise Cancelado("Nenhum registro encontrado.")
    tabela(["#", *cabecalhos], [[numero, *colunas(item)] for numero, item in enumerate(itens, 1)])
    numero = ler_inteiro("Número (Enter cancela)", minimo=1, maximo=len(itens), obrigatorio=False)
    if numero is None:
        raise Cancelado
    return itens[numero - 1]
