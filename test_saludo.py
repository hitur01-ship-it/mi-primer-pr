from saludo import saludo


def test_saludo_incluye_nombre():
    assert saludo("Ana") == "Hola, Ana!"


def test_saludo_con_otro_nombre():
    assert saludo("mundo") == "Hola, mundo!"
