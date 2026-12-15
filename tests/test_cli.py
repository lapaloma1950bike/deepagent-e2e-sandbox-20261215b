import pytest

from minicalc.cli import main


def test_cli_suma(capsys):
    assert main(["2", "+", "3"]) == 0
    assert capsys.readouterr().out.strip() == "5"


def test_cli_resta(capsys):
    assert main(["2", "-", "3"]) == 0
    assert capsys.readouterr().out.strip() == "-1"


def test_cli_multiplicacion(capsys):
    assert main(["2", "*", "3"]) == 0
    assert capsys.readouterr().out.strip() == "6"


def test_cli_division(capsys):
    assert main(["1", "/", "4"]) == 0
    assert capsys.readouterr().out.strip() == "0.25"


def test_cli_division_por_cero(capsys):
    assert main(["1", "/", "0"]) == 2
    assert "no se puede dividir por cero" in capsys.readouterr().err


def test_cli_operacion_desconocida(capsys):
    with pytest.raises(SystemExit):
        main(["2", "%", "3"])
    assert capsys.readouterr().err != ""


def test_cli_argumentos_insuficientes(capsys):
    with pytest.raises(SystemExit):
        main(["2", "+"])
    assert capsys.readouterr().err != ""
