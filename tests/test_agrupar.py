"""Tests de agrupar (hito 1, N.1 de la corrección V4)."""

import pytest

from menairos_demo_h1.agrupar import agrupar


def test_cuenta_cuantas_veces_aparece_cada_valor() -> None:
    assert agrupar(["a", "b", "a"]) == {"a": 2, "b": 1}


def test_sin_valores_da_un_diccionario_vacio() -> None:
    assert agrupar([]) == {}


def test_un_solo_valor_repetido() -> None:
    assert agrupar(["x", "x", "x", "x"]) == {"x": 4}


def test_valores_todos_distintos_cuentan_uno() -> None:
    assert agrupar([3, 1, 2]) == {3: 1, 1: 1, 2: 1}


def test_las_claves_salen_por_orden_de_primera_aparicion() -> None:
    assert list(agrupar(["b", "a", "b", "c", "a"])) == ["b", "a", "c"]


def test_valores_hashables_de_otros_tipos() -> None:
    # Tuplas, None y frozenset son hashables y valen como claves.
    valores = [(1, 2), None, (1, 2), frozenset({1}), None, None]
    assert agrupar(valores) == {(1, 2): 2, None: 3, frozenset({1}): 1}


def test_distingue_mayusculas_y_no_recorta() -> None:
    assert agrupar(["a", "A", " a", "a"]) == {"a": 2, "A": 1, " a": 1}


def test_valores_iguales_de_distinto_tipo_se_unen_como_en_un_dict() -> None:
    # 1 == 1.0 == True y tienen el mismo hash: son la misma clave de diccionario.
    assert agrupar([1, 1.0, True]) == {1: 3}


def test_acepta_cualquier_iterable_y_lo_recorre_una_sola_vez() -> None:
    assert agrupar(x for x in "abca" if x != "c") == {"a": 2, "b": 1}
    assert agrupar(iter([1, 1, 2])) == {1: 2, 2: 1}
    assert agrupar((1, 1)) == {1: 2}


def test_una_cadena_cuenta_sus_caracteres() -> None:
    assert agrupar("abca") == {"a": 2, "b": 1, "c": 1}


def test_no_modifica_la_lista_de_entrada() -> None:
    valores = ["a", "b", "a"]
    agrupar(valores)
    assert valores == ["a", "b", "a"]


def test_cada_llamada_devuelve_un_diccionario_nuevo() -> None:
    primero = agrupar(["a"])
    primero["a"] = 99
    assert agrupar(["a"]) == {"a": 1}


def test_los_recuentos_son_int() -> None:
    assert all(type(n) is int for n in agrupar(["a", "a", "b"]).values())


@pytest.mark.parametrize("valor", [[1], {1}, {"a": 1}])
def test_un_valor_no_hashable_lanza_type_error(valor: object) -> None:
    with pytest.raises(TypeError):
        agrupar(["a", valor])  # pyright: ignore[reportArgumentType]


def test_algo_que_no_es_iterable_lanza_type_error() -> None:
    with pytest.raises(TypeError):
        agrupar(None)  # pyright: ignore[reportArgumentType]
    with pytest.raises(TypeError):
        agrupar(3)  # pyright: ignore[reportArgumentType]
