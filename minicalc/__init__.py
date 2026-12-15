"""Operaciones aritméticas mínimas."""


def add(a, b):
    """Devuelve la suma de `a` y `b`."""
    return a + b


def sub(a, b):
    """Devuelve la resta de `a` menos `b`."""
    return a - b


def mul(a, b):
    """Devuelve el producto de `a` por `b`."""
    return a * b


def div(a, b):
    """Devuelve el cociente de `a` entre `b`.

    Lanza `ValueError` si `b` es 0.
    """
    if b == 0:
        raise ValueError("no se puede dividir por cero")
    return a / b
