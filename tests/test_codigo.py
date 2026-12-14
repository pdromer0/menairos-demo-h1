"""Tests de es_codigo_valido (hito 1, T-02)."""

from collections.abc import Iterator
from unittest.mock import Mock

import pytest

from menairos_demo_h1.codigo import es_codigo_valido


@pytest.mark.parametrize("codigo", ["AB12CD34", "00000000", "ZZZZZZZZ", "A1B2C3D4"])
def test_codigo_valido(codigo: str) -> None:
    assert es_codigo_valido(codigo) is True


@pytest.mark.parametrize("codigo", ["AB12CD3", "AB12CD345", "A", "AB12CD34AB12CD34"])
def test_longitud_distinta_de_8(codigo: str) -> None:
    assert es_codigo_valido(codigo) is False


def test_cadena_vacia() -> None:
    assert es_codigo_valido("") is False


@pytest.mark.parametrize("codigo", ["ab12cd34", "Ab12CD34", "AB12CD3a"])
def test_minusculas(codigo: str) -> None:
    assert es_codigo_valido(codigo) is False


@pytest.mark.parametrize(
    "codigo",
    [
        "AB12CD3!",
        "AB12-D34",
        "AB12 D34",
        "AB12CD3_",
        # Los vecinos de los rangos: "/" va antes de "0", ":" después de "9",
        # "@" antes de "A" y "[" después de "Z".
        "AB12CD3/",
        "AB12CD3:",
        "AB12CD3@",
        "AB12CD3[",
    ],
)
def test_simbolos(codigo: str) -> None:
    assert es_codigo_valido(codigo) is False


@pytest.mark.parametrize(
    "codigo", ["AB12CD34\n", "\nAB12CD34", " AB12CD34", "AB12CD34 "]
)
def test_espacios_y_saltos_de_linea(codigo: str) -> None:
    assert es_codigo_valido(codigo) is False


@pytest.mark.parametrize(
    "codigo",
    [
        "AB12CD3²",  # superíndice: isdigit() da True
        "ABCDEFGÉ",  # isupper() da True
        "AB12CD3٣",  # dígito árabe-índico: \d lo acepta
        "ＡB12CD34",  # A de ancho completo
        "ABCDEFGK",  # signo Kelvin: con IGNORECASE casa con [A-Z]
    ],
)
def test_caracteres_no_ascii(codigo: str) -> None:
    assert es_codigo_valido(codigo) is False


@pytest.mark.parametrize(
    "codigo",
    [
        None,
        12345678,
        1.5,
        True,
        b"AB12CD34",
        bytearray(b"AB12CD34"),
        ["AB12CD34"],
        object(),
    ],
)
def test_lo_que_no_es_str_da_false_sin_lanzar(codigo: object) -> None:
    assert es_codigo_valido(codigo) is False


class _CodigoRaro(str):
    """Subclase de str cuyos métodos lanzan: la validación no debe usarlos."""

    def __len__(self) -> int:
        raise RuntimeError("no se usa")

    def __iter__(self) -> Iterator[str]:
        raise RuntimeError("no se usa")


def test_subclase_de_str_se_valida_por_su_contenido() -> None:
    assert es_codigo_valido(_CodigoRaro("AB12CD34")) is True
    assert es_codigo_valido(_CodigoRaro("ab12cd34")) is False


class _FingeSerStr:
    """No es str, pero su __class__ dice que sí: isinstance() se lo cree."""

    @property
    def __class__(self) -> type:  # type: ignore[override]
        return str


@pytest.mark.parametrize(
    "codigo", [Mock(spec=str), _FingeSerStr()], ids=["mock", "finge_ser_str"]
)
def test_lo_que_finge_ser_str_da_false_sin_lanzar(codigo: object) -> None:
    assert isinstance(codigo, str)
    assert es_codigo_valido(codigo) is False


class _ClassLanza:
    """Leer su __class__ lanza: isinstance() propaga la excepción."""

    @property
    def __class__(self) -> type:  # type: ignore[override]
        raise RuntimeError("no se usa")


class _AtributosLanzan:
    """Leer cualquier atributo lanza, también __class__."""

    def __getattribute__(self, name: str) -> object:
        raise RuntimeError("no se usa")


class _SubclaseClassLanza(str):
    """Subclase de str cuyo __class__ lanza: se valida por su contenido."""

    @property
    def __class__(self) -> type:  # type: ignore[override]
        raise RuntimeError("no se usa")


# Se pasan las clases y se instancian en el test: pytest lee __class__ al recoger
# los parámetros y lanzaría antes de llegar al test.
@pytest.mark.parametrize(
    "clase",
    [_ClassLanza, _AtributosLanzan],
    ids=["class_lanza", "atributos_lanzan"],
)
def test_lo_que_lanza_al_leer_class_da_false_sin_lanzar(clase: type) -> None:
    codigo = clase()
    with pytest.raises(RuntimeError):
        isinstance(codigo, str)
    assert es_codigo_valido(codigo) is False


def test_subclase_de_str_con_class_que_lanza_se_valida_por_su_contenido() -> None:
    assert es_codigo_valido(_SubclaseClassLanza("AB12CD34")) is True
    assert es_codigo_valido(_SubclaseClassLanza("ab12cd34")) is False
