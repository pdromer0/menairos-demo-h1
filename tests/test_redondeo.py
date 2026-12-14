"""Tests de redondear (hito 1, T-03). Modo decidido por Pedro: hacia el par."""

import math

import pytest

from menairos_demo_h1.redondeo import redondear


@pytest.mark.parametrize(
    ("valor", "esperado"), [(2.4, 2), (2.6, 3), (-2.4, -2), (-2.6, -3)]
)
def test_redondea_al_entero_mas_cercano(valor: float, esperado: int) -> None:
    assert redondear(valor) == esperado


@pytest.mark.parametrize(
    ("valor", "esperado"),
    [
        (2.5, 2),
        (3.5, 4),
        (-0.5, 0),
        (-2.5, -2),
        (0.5, 0),
        (1.5, 2),
        (-1.5, -2),
        (-3.5, -4),
    ],
)
def test_justo_en_medio_va_al_par(valor: float, esperado: int) -> None:
    assert redondear(valor) == esperado


@pytest.mark.parametrize("valor", [2.5, 3.5, -0.5, -2.5, 2.4, 3, 0.0, -0.0])
def test_devuelve_int(valor: float) -> None:
    resultado = redondear(valor)
    assert type(resultado) is int


@pytest.mark.parametrize("valor", [3, 0, -7, 10**400])
def test_un_int_se_devuelve_igual(valor: int) -> None:
    assert redondear(valor) == valor
    assert type(redondear(valor)) is int


def test_un_float_enorme_no_pierde_valor() -> None:
    assert redondear(1e300) == int(1e300)


@pytest.mark.parametrize("valor", [math.nan, math.inf, -math.inf])
def test_nan_e_infinito_lanzan_value_error(valor: float) -> None:
    with pytest.raises(ValueError):
        redondear(valor)


@pytest.mark.parametrize(
    "valor", [None, "3", "2.5", b"3", [2.5], True, False, 2.5 + 0j]
)
def test_otro_tipo_lanza_type_error(valor: object) -> None:
    with pytest.raises(TypeError):
        redondear(valor)  # type: ignore[arg-type]
