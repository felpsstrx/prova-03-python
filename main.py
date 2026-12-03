import sys

from erros import ErroBanco
from menus.inicio import iniciar


def main():
    try:
        iniciar()
    except (KeyboardInterrupt, EOFError):
        print()
    except ErroBanco as erro:
        print(erro)
        sys.exit(1)
    print("Até logo.")


if __name__ == "__main__":
    main()
