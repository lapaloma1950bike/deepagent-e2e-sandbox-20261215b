from minicalc import mul


def test_mul_enteros():
    assert mul(2, 3) == 6


def test_mul_negativos():
    assert mul(-2, 3) == -6


def test_mul_por_cero():
    assert mul(5, 0) == 0
