import pytest

from minicalc import div


def test_div_enteros():
    assert div(6, 3) == 2


def test_div_resultado_decimal():
    assert div(1, 4) == 0.25


def test_div_negativos():
    assert div(-6, 3) == -2


def test_div_por_cero_lanza_value_error():
    with pytest.raises(ValueError):
        div(1, 0)
