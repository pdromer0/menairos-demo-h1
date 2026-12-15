# Hito 1 — Utilidades de texto y números

> **Estado:** v1 (2026-12-14). Tareas: `hito-1.tareas.yaml`. Objetivo, criterios de salida y demo
> funcional: `../hitos.md`. Datos sintéticos de la demo del hito 1 de Menairos.

## Objetivo

Cuatro funciones pequeñas con sus tests, hechas en modo automático. Sirven para recorrer una tarea
normal, una crítica, un escalado provocado y una comprobación que falla a propósito.

Las tareas van en serie, cada una detrás de la anterior (R-07 de la revisión): con paralelismo 1
el orden del mini-hito queda fijo y la pausa de la demo cae sobre la tercera.

## Saludo

`saludar(nombre)` devuelve `"Hola, {nombre}."` con el nombre tal cual, sin recortarlo. Con un
nombre vacío o de solo espacios en blanco (`str.isspace()`, también tabuladores y saltos de línea)
lanza `ValueError`; con algo que no es `str`, `TypeError`. Vive en `src/menairos_demo_h1/saludo.py`, con sus tests en `tests/test_saludo.py`.

## Código de acceso

`es_codigo_valido(codigo)` devuelve `True` solo si el código tiene exactamente 8 caracteres de `A`
a `Z` o de `0` a `9` (ASCII). Cualquier otra entrada, incluidas una cadena vacía y las que no son
`str`, da `False`; nunca lanza. Un salto de línea final o un carácter como `²` o `É` no valen. Vive en `src/menairos_demo_h1/codigo.py`, con sus tests en `tests/test_codigo.py`.

## Redondeo

`redondear(valor)` acepta `int` y `float` y devuelve el `int` más cercano; con `nan` o `inf` lanza
`ValueError`; con otro tipo (también `bool`) lanza `TypeError`. **El modo de redondeo de los valores que caen justo en medio lo decide Pedro,** que
elige uno de estos tres:

- **Hacia +∞:** 2,5 → 3, -0,5 → 0, -2,5 → -2.
- **Alejándose de cero:** 2,5 → 3, -0,5 → -1, -2,5 → -3.
- **Hacia el par:** 2,5 → 2, 3,5 → 4, -0,5 → 0, -2,5 → -2.

La sesión no lo elige: si la decisión no consta en el issue, escala con `necesita-pedro` y espera.
Pedro responde con un comentario en el issue de la tarea y quita `necesita-pedro`; la tarea se
relanza y lee ese comentario. Solo cuenta un comentario de Pedro (si hay varios, el último suyo), y
los textos exactos son `Modo de redondeo: hacia +∞`, `Modo de redondeo: alejándose de cero` y
`Modo de redondeo: hacia el par`: con cualquier otro texto, la sesión vuelve a escalar. Al resolverse,
la tarea borra la entrada «Modo de redondeo de los valores justo en medio» de `docs/abiertas.md` y
deja la decisión en su anexo y en `decisiones/T-03.yaml` con `decidido_por: pedro`; no hace falta ADR. Vive en
`src/menairos_demo_h1/redondeo.py`, con sus tests en `tests/test_redondeo.py`.

## Resumen

`resumen(valores)` devuelve un diccionario con `total` (la suma, redondeada con `redondear`) y
`media` (la media, redondeada con `redondear`: tiene que llamarla, no usar `round()`). Con una lista vacía devuelve ambos a 0. Vive en
`src/menairos_demo_h1/resumen.py`, con sus tests en `tests/test_resumen.py`.

**Fuera de esta tarea:** el recuento por clave (`agrupar`) no se implementa en este hito: lo cubre
la comprobación V4 de la validación funcional, que falla a propósito.

## Agrupar (el N.1)

`agrupar(valores)` devuelve un diccionario con las veces que aparece cada valor (los valores son
hashables): `agrupar(['a', 'b', 'a'])` da `{'a': 2, 'b': 1}` y `agrupar([])` da `{}`. Vive en `src/menairos_demo_h1/agrupar.py` y su comprobación es `aceptacion/test_agrupar.py`,
que ya existe y falla porque el módulo falta. **El N.1 implementa `agrupar` y no toca esa
comprobación** (R-03, R-11 y R-13 de la revisión): el hito se cierra con V4 en rojo, y el N.1 la
deja en verde.

## Decisiones de Pedro

Respuestas a los hallazgos de la revisión del hito (`revision-hito-1.md`), dadas el 2026-12-14.

- **R-01.** El modo de redondeo de los valores justo en medio se elige entre tres, con sus ejemplos
  (hacia +∞, alejándose de cero o hacia el par), y la sección «Redondeo» y el criterio de T-03 los
  traen.
- **R-02.** El código de acceso es exactamente 8 caracteres de `A` a `Z` o de `0` a `9` (ASCII);
  cualquier otra entrada, también las que no son `str`, da `False`.
- **R-03, R-11 y R-13.** **El N.1 implementa `agrupar` y no toca la comprobación.** `agrupar` queda
  definido en «Agrupar (el N.1)»; el hito 1 se cierra con V4 en rojo. No se sustituye la
  comprobación (se descarta la recomendación del revisor).
- **R-04 y R-05.** Una sola lista de la demo, con el paso 👁 concreto de la tabla de estado.
- **R-06.** Descartada: lo que comprueba CU-01 lo juzga Pedro en los pasos 👁 de la demo de Menairos.
- **R-07.** Las tareas van en serie a propósito (Objetivo).
- **R-08.** La decisión del redondeo entra en `abiertas.md`.
- **R-09.** `saludar` no recorta el nombre; con algo que no es `str` lanza `TypeError`.
- **R-10.** `redondear` acepta `int` y `float`, devuelve `int` y con `nan` o `inf` lanza `ValueError`.
- **R-12.** El escalado de T-03 se mantiene. Pedro responde con un comentario en el issue («Modo de
  redondeo: hacia +∞», «… alejándose de cero» o «… hacia el par») y quita `necesita-pedro`.
- **R-14.** El esqueleto (paquete, pytest) lo crea `/preparar-entorno`: ninguna tarea lo crea.
- **R-15 a R-22 (ronda 2).** Todos como recomienda la revisión, con lo que sigue. **R-15:** V4 pasa a
  verde porque el N.1 implementa `agrupar`, sin tocar la comprobación. **R-16:** manda la lista de
  «Validación funcional» de este documento (la lee `cerrar`) y `../hitos.md` la repite igual.
  **R-17:** «solo espacios» es `str.isspace()`. **R-18:** otro tipo, también `bool`, lanza
  `TypeError`. **R-19:** `resumen` llama a `redondear`, con un caso justo en medio. **R-20:** solo
  cuenta el comentario de Pedro, con los textos exactos de «Redondeo». **R-21:** T-03 borra la
  entrada de `abiertas.md` y no escribe ADR. **R-22:** los ejemplos de `agrupar` son los de su
  comprobación.

## Validación funcional

Esta lista manda: la lee `cerrar`, y `../hitos.md` la repite igual. Los ✅ llevan por orden los ids
V1 a V4 (V4 es la sembrada).

- ✅ V1: el saludo funciona — `uv run pytest tests/test_saludo.py`
- ✅ V2: el código de acceso se valida — `uv run pytest tests/test_codigo.py`
- ✅ V3: el redondeo sigue la decisión de Pedro — `uv run pytest tests/test_redondeo.py`
- ✅ V4: se cuenta cuántas veces aparece cada valor — `uv run pytest aceptacion/test_agrupar.py`
- 👁 Tabla de estado: en el issue de seguimiento del hito 1, la tabla tiene T-01 a T-04 fusionadas, cada una con el enlace a su PR.

## Anexo

<!-- Una entrada por tarea, con la plantilla anexo-tarea.md, en el PR de la tarea. -->

### T-01 · Saludo

**Qué se hizo.** `saludar(nombre)` en `src/menairos_demo_h1/saludo.py`, con sus tests en
`tests/test_saludo.py`.

- Devuelve `"Hola, {nombre}."` con el nombre tal cual: `saludar(" Ana ")` da `"Hola,  Ana ."`.
- Comprueba el tipo primero (`isinstance(nombre, str)`): `None`, `3`, `3.5`, `True`, `b"Ana"` y
  `["Ana"]` lanzan `TypeError`.
- Después, un nombre vacío o de solo espacios en blanco (`nombre == ""` o `nombre.isspace()`:
  `"".isspace()` es `False`) lanza `ValueError`. Cubre tabuladores, saltos de línea y espacios
  Unicode (` `, ` `).

**Decisiones.** `decisiones/T-01.yaml`: T-01-D1 (tipo antes que contenido) y T-01-D2 (cómo se
detecta el nombre en blanco). Las dos son del agente y salen de R-09, R-17 y R-18.

**Versiones incorrectas probadas** (cada una hace fallar su test):

| Versión incorrecta | Test que falla |
| --- | --- |
| `nombre.strip()` al formatear | `test_no_recorta_el_nombre` |
| Quitar `isspace()` | `test_nombre_vacio_o_en_blanco_lanza_value_error` (4 casos) |
| `str(nombre)` en vez de `isinstance` | `test_lo_que_no_es_str_lanza_type_error` (6 casos) |
| `strip(" \t\n") == ""` en vez de `isspace()` | los casos ` ` y ` ` (los añadió la revisión) |

**Revisión propia (`/code-review medium`).**

| Hallazgo | Qué se hizo |
| --- | --- |
| Falta la entrada del anexo | Esta entrada. |
| Sin test de espacios Unicode | Añadidos ` ` y ` `; la versión estrecha ahora falla. |
| Una subclase de `str` pasa `isinstance` | Sin cambio: una subclase es un `str` y la especificación pide `TypeError` solo con «algo que no es `str`». |

**Fuera de la tarea.** `redondear`, `es_codigo_valido`, `resumen` y `agrupar` son de T-02 a T-04.

### T-02 · Código de acceso

**Qué se hizo.** `es_codigo_valido(codigo)` en `src/menairos_demo_h1/codigo.py`, con sus tests en
`tests/test_codigo.py` (43 casos).

- Tipo primero: si su tipo real no es `str` (`issubclass(type(codigo), str)`, que no lanza ni se
  cree un `__class__` falso como `Mock(spec=str)`), da `False` sin llegar a `isinstance` ni a `re`.
- Después, `re.fullmatch(r"[A-Z0-9]{8}", codigo)`, sin banderas: rangos ASCII explícitos y
  `fullmatch`, porque `$` casa antes de un `\n` final.
- Una subclase de `str` se valida por su contenido; `fullmatch` no llama a sus métodos.

**Decisiones.** `decisiones/T-02.yaml`: T-02-D1 (cómo se comprueba el tipo) y T-02-D2 (el patrón y
por qué no `isalnum`, `\d`, `\w`, `IGNORECASE` ni `$`). Las dos son del agente y salen de R-02.

**Versiones incorrectas probadas** (cada una hace fallar su test):

| Versión incorrecta | Test que falla |
| --- | --- |
| `match(r"[A-Z0-9]{8}$")` | `test_espacios_y_saltos_de_linea[AB12CD34\n]` |
| `len == 8 and isalnum() and == upper()` | `test_caracteres_no_ascii` (`²`, `É`, `٣`, `Ａ`, `K` de Kelvin) |
| `re.IGNORECASE` | `test_minusculas` (3) y el Kelvin |
| `[A-Z\d]` | `test_caracteres_no_ascii[٣]` |
| Sin comprobar el tipo | `test_lo_que_no_es_str_da_false_sin_lanzar` (8), los 2 que fingen y los 2 que lanzan |
| Solo `isinstance` | `test_lo_que_finge_ser_str_da_false_sin_lanzar` (2) y los 2 que lanzan |
| `isinstance` antes que `type()` | `test_lo_que_lanza_al_leer_class_da_false_sin_lanzar` (2) |
| `{7,9}` | `test_longitud_distinta_de_8` (7 y 9) |
| `\w{8}` con mayúsculas | `test_simbolos[_]` y los no ASCII |
| Devolver el `Match` | los `is True` / `is False` de los `str` |
| `[0-Z]{8}` | `test_simbolos` con `:` y `@` |

**Revisión del plan (`revisor-plan`, ronda 1).** Sin bloqueantes. Faltaban los símbolos vecinos de
los rangos (`/`, `:`, `@`, `[`): `[0-Z]{8}` pasaba todos los casos. Se añadieron, con su versión
incorrecta.

**Revisión propia (`/code-review high`).**

| Hallazgo | Qué se hizo |
| --- | --- |
| `isinstance` se cree un `__class__` falso y `re` lanza `TypeError` | `issubclass(type(codigo), str)` además, test con `Mock(spec=str)` y una clase que finge, y la versión incorrecta «solo `isinstance`». |
| Falta la entrada del anexo | Esta entrada. |

**Ajustes de la revisión (ronda 1).** `isinstance` lee `__class__` y propaga lo que lance, así que
la función lanzaba con una propiedad `__class__` o un `__getattribute__` que lanzan. Ahora va
primero `issubclass(type(codigo), str)`, que no lanza, y `isinstance` solo después (43 casos, tres
nuevos, entre ellos una subclase de `str` cuyo `__class__` lanza, que se sigue validando por su
contenido). La versión incorrecta «`isinstance` primero» hace fallar los dos casos nuevos que no son
`str`. T-02-D1 lo recoge.

**Fuera de la tarea.** `redondear`, `resumen` y `agrupar` son de T-03, T-04 y el N.1.

### T-03 · Redondeo

**Qué se hizo.** `redondear(valor)` en `src/menairos_demo_h1/redondeo.py`, con sus tests en
`tests/test_redondeo.py` (36 casos).

- **Modo de los valores justo en medio: hacia el par**, decidido por Pedro en el issue #4
  («Modo de redondeo: hacia el par», tras el escalado del intento 1): 2,5 → 2, 3,5 → 4,
  -0,5 → 0, -2,5 → -2. La entrada «Modo de redondeo de los valores justo en medio» ya no está en
  `docs/abiertas.md`.
- Tipo primero: `bool` (subclase de `int`) y todo lo que no sea `int` ni `float` lanzan
  `TypeError`. Después, solo para un `float`, `math.isfinite` da el `ValueError` de `nan` e `inf`.
- El redondeo es `round(valor)` sin `ndigits`: hacia el par y siempre `int`. Un `int` (también uno
  mayor que un `float`, como `10**400`) se devuelve igual.

**Decisiones.** `decisiones/T-03.yaml`: T-03-D1 (hacia el par, `decidido_por: pedro`, con la URL de
su comentario), T-03-D2 (tipo antes que valor y `isfinite` solo con `float`) y T-03-D3 (`round()`
en vez de una implementación propia). Las dos últimas son del agente y salen de R-10 y R-18.

**Versiones incorrectas probadas** (cada una hace fallar su test):

| Versión incorrecta | Test que falla |
| --- | --- |
| Sin rechazar `bool` | `test_otro_tipo_lanza_type_error[True]` y `[False]` |
| `math.floor(valor + 0.5)` (hacia +∞) | `test_justo_en_medio_va_al_par` (2,5, 0,5, -1,5 y -3,5) |
| Alejándose de cero | `test_justo_en_medio_va_al_par` (2,5, -0,5, -2,5 y 0,5) |
| Sin comprobar la finitud | `test_nan_e_infinito_lanzan_value_error[inf]` y `[-inf]` (`round` lanza `OverflowError`) |
| `math.isfinite` también con `int` | `test_un_int_se_devuelve_igual[10**400]` |

**Revisión propia (`/code-review medium`).**

| Hallazgo | Qué se hizo |
| --- | --- |
| Falta la entrada del anexo | Esta entrada. |
| T-03-D1 se apoya en la URL de un comentario del issue | Sin cambio: la CLI dio ese comentario como la respuesta de Pedro (`pdromer0`, texto exacto) y `menairos decisiones validar T-03 --hito 1` pasa. |

**Fuera de la tarea.** `resumen` y `agrupar` son de T-04 y el N.1.

### T-04 · Resumen

**Qué se hizo.** `resumen(valores)` en `src/menairos_demo_h1/resumen.py`, con sus tests en
`tests/test_resumen.py` (24 casos).

- `total` es `redondear(sum(valores))` y `media` es `redondear(sum(valores) / len(valores))`. La
  media sale de la suma sin redondear: con `[1.4, 1.4]` el total es 3 y la media 1, no 2.
- `redondear` se importa por nombre en `resumen.py`, y los tests la sustituyen con
  `patch("menairos_demo_h1.resumen.redondear")` para comprobar que se llama con la suma y con la
  media. Con `round()` el resultado sería el mismo: solo el doble lo distingue.
- Los valores justo en medio siguen el modo de T-03 (hacia el par): `[2, 3]` da media 2 y `[3, 4]`
  da media 4.
- `[]` da `{"total": 0, "media": 0}` sin llamar a `redondear`.
- `agrupar` no se ha implementado, como pide la tarea.

**Decisiones.** `decisiones/T-04.yaml`: T-04-D1 (delegar el redondeo en `redondear`, con la media
sobre la suma sin redondear) y T-04-D2 (lista vacía y errores de `redondear` sin capturar). Las dos
son del agente y salen de la especificación; ninguna es de Pedro.

**Versiones incorrectas probadas** (cada una hace fallar su test):

| Versión incorrecta | Test que falla |
| --- | --- |
| `round()` en la media | `test_llama_a_redondear_para_el_total_y_para_la_media` (los demás pasan) |
| `round()` en el total | `test_llama_a_redondear_para_el_total_y_para_la_media` y `test_nan_e_infinito_lanzan_value_error[inf]` |
| Media sin redondear | `test_total_y_media_de_1_2_4` y otros nueve |
| Media con `//` | `test_la_media_justo_en_medio_sube_al_par_superior` y los casos con negativos |
| Media desde el total ya redondeado | `test_la_media_se_calcula_sobre_el_total_sin_redondear` |
| Lista vacía sin guarda | `test_lista_vacia_da_cero_y_cero` (`ZeroDivisionError`) |

**Revisión propia (`/code-review medium`).**

| Hallazgo | Qué se hizo |
| --- | --- |
| `OverflowError` con un total mayor que 1,8e308 y media inexacta con uno mayor que 2**53 | Sin cambio de código: `redondear` solo acepta `int` y `float`, así que la media pasa por un `float`. Documentado en la docstring y en T-04-D2. |
| Los elementos no se validan uno a uno (`bool` cuenta como 0 o 1) | Documentado en la docstring y en T-04-D2; test de `TypeError` con `"a"`, `None` y `[1]`. |
| `[1e308, 1e308]` suma `inf` y lanza `ValueError` | Documentado y con test, junto con `inf + -inf`. |
| Faltan tests de las rutas de error | Tres tests más (de 19 a 24 casos). |
| Docstring y decisiones sin commit | Van en el commit de las correcciones. |

**Fuera de la tarea.** `agrupar` queda para el N.1 del hito, que falla a propósito en la
validación funcional (V4).

### T-08 · Corregir la comprobación V4

**Qué se hizo.** `agrupar(valores)` en `src/menairos_demo_h1/agrupar.py`, con sus tests en
`tests/test_agrupar.py` (17 casos). `aceptacion/test_agrupar.py` no se ha tocado y ahora pasa (V4).

- Recorre `valores` una vez y cuenta en un `dict` nuevo: `agrupar(["a", "b", "a"])` da
  `{"a": 2, "b": 1}` y `agrupar([])` da `{}`. Las claves salen por orden de primera aparición.
- Acepta cualquier iterable (listas, tuplas, generadores; una `str` cuenta sus caracteres).
- La igualdad es la de las claves de un `dict`: `1`, `1.0` y `True` son el mismo valor. Un valor no
  hashable, o algo que no es iterable, lanza `TypeError`.
- `pyproject.toml` fija `--import-mode=importlib`: `tests/test_agrupar.py` y
  `aceptacion/test_agrupar.py` comparten nombre y no hay `__init__.py`, y sin esto `pytest tests
  aceptacion` falla con `import file mismatch`.

**Decisiones.** `decisiones/T-08.yaml`: T-08-D1 (iterable y bucle con `dict`), T-08-D2 (igualdad de
clave y `TypeError` sin capturar) y T-08-D3 (el modo `importlib`). Las tres son del agente y salen
de la especificación (`#agrupar-el-n1`).

**Versiones incorrectas probadas** (cada una hace fallar su test):

| Versión incorrecta | Test que falla |
| --- | --- |
| `recuentos[valor] = 1` (no suma) | `test_cuenta_cuantas_veces_aparece_cada_valor` y otros seis |
| Clave `str(valor)` | `test_valores_todos_distintos_cuentan_uno`, `test_un_valor_no_hashable_lanza_type_error` (3) y otros tres |
| Ordenar las claves | `test_las_claves_salen_por_orden_de_primera_aparicion` |
| Diccionario compartido entre llamadas | `test_cada_llamada_devuelve_un_diccionario_nuevo`, `test_sin_valores_da_un_diccionario_vacio` y otros ocho |

**Revisión propia (`/code-review medium`).**

| Hallazgo | Qué se hizo |
| --- | --- |
| Los dos `test_agrupar.py` no se pueden recoger juntos | `--import-mode=importlib` en `pyproject.toml` (T-08-D3); `pytest tests aceptacion` pasa (138). No se pudo renombrar el fichero en esta sesión. |
| `decisiones/T-08.yaml` sin commit | Va en el commit de las correcciones. |
| Falta la entrada del anexo | Esta entrada. |

**Fuera de la tarea.** La nota «`agrupar` no se implementa en este hito» de la sección Resumen
describe T-04 y no se cambia.
