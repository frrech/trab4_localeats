import pytest

from regras import calcular_desconto


@pytest.mark.parametrize(
    ("valor_pedido", "desconto_esperado"),
    [
        (50, 0),
        (99.99, 0),
        (100, 10),
        (250, 25),
    ],
)
def test_calcula_desconto(valor_pedido, desconto_esperado):
    assert calcular_desconto(valor_pedido) == pytest.approx(desconto_esperado)


def test_calcula_desconto_rejeita_valor_negativo():
    with pytest.raises(ValueError, match="não pode ser negativo"):
        calcular_desconto(-1)
