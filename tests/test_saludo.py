"""Tests de saludar (hito 1, T-01)."""

import pytest

from menairos_demo_h1.saludo import saludar


def test_saluda_con_el_nombre() -> None:
    assert saludar("Ana") == "Hola, Ana."


def test_no_recorta_el_nombre() -> None:
    assert saludar(" Ana ") == "Hola,  Ana ."


@pytest.mark.parametrize("nombre", ["", "   ", "\t", "\n", " \t\n ", " ", " "])
def test_nombre_vacio_o_en_blanco_lanza_value_error(nombre: str) -> None:
    with pytest.raises(ValueError):
        saludar(nombre)


@pytest.mark.parametrize("nombre", [None, 3, 3.5, True, b"Ana", ["Ana"]])
def test_lo_que_no_es_str_lanza_type_error(nombre: object) -> None:
    with pytest.raises(TypeError):
        saludar(nombre)  # type: ignore[arg-type]
