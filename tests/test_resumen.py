"""Tests de resumen (hito 1, T-04)."""

import math
from unittest.mock import Mock, call, patch

import pytest

from menairos_demo_h1.resumen import resumen


def test_total_y_media_de_1_2_4() -> None:
    # La media es 7 / 3 = 2,33, que redondear deja en 2.
    assert resumen([1, 2, 4]) == {"total": 7, "media": 2}


def test_la_media_justo_en_medio_sigue_el_modo_de_t03() -> None:
    # 5 / 2 = 2,5: hacia el par (T-03) es 2; hacia +inf o alejándose de cero, 3.
    assert resumen([2, 3]) == {"total": 5, "media": 2}


def test_la_media_justo_en_medio_sube_al_par_superior() -> None:
    # 7 / 2 = 3,5 va a 4 (el par), no a 3.
    assert resumen([3, 4]) == {"total": 7, "media": 4}


def test_lista_vacia_da_cero_y_cero() -> None:
    assert resumen([]) == {"total": 0, "media": 0}


def test_lista_vacia_no_llama_a_redondear() -> None:
    with patch("menairos_demo_h1.resumen.redondear") as doble:
        assert resumen([]) == {"total": 0, "media": 0}
    doble.assert_not_called()


def test_llama_a_redondear_para_el_total_y_para_la_media() -> None:
    # El doble devuelve algo que redondear real nunca daría: si el resultado lo
    # sacara otra cosa (round(), int()...), no saldrían estos valores.
    doble = Mock(side_effect=lambda valor: f"redondeado({valor})")
    with patch("menairos_demo_h1.resumen.redondear", doble):
        resultado = resumen([1, 2, 4])
    assert resultado == {
        "total": "redondeado(7)",
        "media": "redondeado(2.3333333333333335)",
    }
    assert doble.call_args_list == [call(7), call(7 / 3)]


def test_la_media_se_calcula_sobre_el_total_sin_redondear() -> None:
    # Con [1.4, 1.4]: el total 2,8 va a 3 y la media 1,4 va a 1. Si la media saliera
    # del total ya redondeado (3 / 2 = 1,5 -> 2), daría otra cosa.
    assert resumen([1.4, 1.4]) == {"total": 3, "media": 1}


@pytest.mark.parametrize(
    ("valores", "esperado"),
    [
        ([5], {"total": 5, "media": 5}),
        ([-1, -2, -4], {"total": -7, "media": -2}),
        ([-2, -3], {"total": -5, "media": -2}),
        ([0, 0, 0], {"total": 0, "media": 0}),
        ([1.5, 2.5], {"total": 4, "media": 2}),
        ([0.5], {"total": 0, "media": 0}),
        ((1, 2, 4), {"total": 7, "media": 2}),
    ],
)
def test_casos_varios(valores: list[float], esperado: dict[str, int]) -> None:
    assert resumen(valores) == esperado


def test_los_valores_son_int() -> None:
    resultado = resumen([1.5, 2.5])
    assert type(resultado["total"]) is int
    assert type(resultado["media"]) is int


def test_no_modifica_la_lista() -> None:
    valores = [1, 2, 4]
    resumen(valores)
    assert valores == [1, 2, 4]


@pytest.mark.parametrize("malo", [math.nan, math.inf, -math.inf])
def test_nan_e_infinito_lanzan_value_error(malo: float) -> None:
    with pytest.raises(ValueError):
        resumen([1, malo])


def test_inf_menos_inf_da_nan_y_lanza_value_error() -> None:
    with pytest.raises(ValueError):
        resumen([math.inf, -math.inf])


def test_floats_finitos_que_suman_inf_lanzan_value_error() -> None:
    with pytest.raises(ValueError):
        resumen([1e308, 1e308])


@pytest.mark.parametrize("malo", ["a", None, [1]])
def test_un_elemento_que_no_es_numero_lanza_type_error(malo: object) -> None:
    with pytest.raises(TypeError):
        resumen([1, malo])  # type: ignore[list-item]
