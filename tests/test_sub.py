from minicalc import sub


def test_sub_enteros():
    assert sub(5, 3) == 2


def test_sub_negativos():
    assert sub(-1, 1) == -2
