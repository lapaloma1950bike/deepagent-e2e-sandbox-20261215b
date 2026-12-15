"""Interfaz de línea de comandos de minicalc.

Uso: ``python -m minicalc.cli 2 + 3``
"""

import argparse
import sys

from minicalc import add, div, mul, sub

OPERACIONES = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
}


def format_resultado(valor):
    """Devuelve el resultado como texto, sin decimales si es entero."""
    if isinstance(valor, float) and valor.is_integer():
        return str(int(valor))
    return str(valor)


def build_parser():
    """Construye el parser de argumentos: dos números y una operación."""
    parser = argparse.ArgumentParser(
        prog="minicalc",
        description="Calculadora mínima: dos números y una operación.",
    )
    parser.add_argument("a", type=float, help="primer número")
    parser.add_argument(
        "operacion",
        choices=sorted(OPERACIONES),
        metavar="operacion",
        help="operación a realizar: %s" % ", ".join(sorted(OPERACIONES)),
    )
    parser.add_argument("b", type=float, help="segundo número")
    return parser


def main(argv=None):
    """Ejecuta el cálculo y devuelve el código de salida."""
    args = build_parser().parse_args(argv)
    try:
        resultado = OPERACIONES[args.operacion](args.a, args.b)
    except ValueError as error:
        print("error: %s" % error, file=sys.stderr)
        return 2
    print(format_resultado(resultado))
    return 0


if __name__ == "__main__":
    sys.exit(main())
