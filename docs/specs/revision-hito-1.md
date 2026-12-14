# Revisión del hito 1 — Utilidades de texto y números

> **Estado:** 2026-12-14, ronda 2. La escribe el revisor de `/validar-spec`.

## Bloqueantes

- **R-01** · `docs/specs/hito-1.md` § Redondeo — «hacia arriba» admite dos lecturas que dan resultados distintos (+∞: −0,5 → 0; alejándose de cero: −0,5 → −1). El ejemplo de −0,5 no separa «hacia +∞» de «hacia el par»; solo 2,5 las separa. Arrastra a T-04.
  **Cambio:** escribir en la sección y en el criterio 2 de T-03 los tres modos con valores de ejemplo y añadir −2,5 a los tests. **Estado:** resuelto
- **R-02** · `docs/specs/hito-1.md` § Código de acceso — «ASCII» no deja claro si aplica a los dígitos; `isdigit()`/`isupper()` aceptan `'²'` o `'É'`; una regex con `$` acepta `'AB12CD34\n'`; no se dice qué pasa con entradas que no son `str`.
  **Cambio:** «exactamente 8 caracteres de A–Z o 0–9 (ASCII); cualquier otra entrada, también las que no son str, da False», y un criterio en T-02 con 'AB12CD3²', 'ABCDEFGÉ', 'AB12CD34\n' y None. **Estado:** resuelto
- **R-03** · `docs/specs/hito-1.md` § Validación funcional — el paso V4 depende de un fichero que ninguna tarea crea y de una función `agrupar` sin firma ni comportamiento en ningún documento; quien haga el N.1 no tiene especificación para que pase. Ver R-11.
  **Cambio:** según R-11, definir qué hace el N.1 con V4, o especificar `agrupar` y añadirlo a `docs/diseno.md`. **Estado:** resuelto

## Mejoras

- **R-04** · `docs/hitos.md` § Demo funcional — tiene 4 pasos y la especificación tiene 5; V4 solo se deduce contando.
  **Cambio:** una sola fuente y numerar V1–V5. **Estado:** resuelto
- **R-05** · `docs/specs/hito-1.md` § Validación funcional — el paso 👁 de la tabla de estado no es comprobable.
  **Cambio:** «en el issue de seguimiento del hito 1, la tabla tiene T-01 a T-04 fusionadas, con el enlace a su PR». **Estado:** resuelto
- **R-06** · `docs/producto.md` § Casos de uso — nada valida CU-01 (trato de crítica de T-02, escalado de T-03, cuatro PR en main).
  **Cambio:** añadir pasos 👁 comprobables. **Estado:** descartado: lo que comprueba CU-01 lo juzgan los pasos 👁 de la demo de Menairos
- **R-07** · `docs/specs/hito-1.tareas.yaml` § T-02 — las dependencias T-02→T-01 y T-03→T-02 sobran; los módulos son independientes y solo T-04→T-03 está justificada.
  **Cambio:** quitarlas o justificar la serie en el Objetivo. **Estado:** resuelto
- **R-08** · `docs/abiertas.md` § Preguntas abiertas — está vacío, pero el modo de redondeo y lo que hace el N.1 con V4 quedan abiertos.
  **Cambio:** añadir «### Modo de redondeo de los valores justo en medio» con su Justificación. **Estado:** resuelto
- **R-09** · `docs/specs/hito-1.md` § Saludo — no dice si `saludar(' Ana ')` recorta, ni qué pasa con una entrada que no es cadena; el criterio «tres casos» no los enumera.
  **Cambio:** decidir y enumerar 'Ana', '' y '   '. **Estado:** resuelto
- **R-10** · `docs/specs/hito-1.md` § Redondeo — no dice el tipo de retorno, si acepta `int` ni qué hace con `nan` o `inf`.
  **Cambio:** «acepta int y float, devuelve int; con nan o inf lanza ValueError» y un criterio en T-03. **Estado:** resuelto
- **R-15** · `docs/producto.md` § Criterios de éxito — dice «la comprobación sembrada se corrige en el N.1». En cambio, `docs/specs/hito-1.md` § Agrupar (el N.1) y § Decisiones de Pedro (R-03, R-11 y R-13) dicen que «el N.1 implementa `agrupar` y no toca esa comprobación». Leído al pie de la letra, «se corrige la comprobación» es justo la opción que Pedro descartó en R-11. Queda un resto de la contradicción de R-11.
  **Cambio:** «Las cuatro tareas llegan a `main` y, en el N.1, la comprobación sembrada (V4) pasa a verde porque se implementa `agrupar`, sin tocar la comprobación». **Estado:** resuelto
- **R-16** · `docs/specs/hito-1.md` § Validación funcional — R-04 está marcado `resuelto` («una sola fuente») y Pedro decidió «una sola lista de la demo». Aun así, la lista sigue copiada en dos sitios: `docs/hitos.md` § Demo funcional (numerada del 1 al 5) y `hito-1.md` § Validación funcional (sin numerar, con «V1 a V4 por orden de los ✅»). Además, la cabecera de `hito-1.md` remite la demo funcional a `../hitos.md`. Hoy las dos copias coinciden, pero nada impide que se separen, y el paso 👁 no tiene id en ninguna de las dos.
  **Cambio:** dejar la lista solo en `docs/hitos.md`, con los ids V1–V5 escritos en cada paso, y que `hito-1.md` § Validación funcional remita a ella. Si no, decir de forma explícita cuál de las dos manda. **Estado:** resuelto
- **R-17** · `docs/specs/hito-1.tareas.yaml` § T-01 — viene de R-09. La sección Saludo dice que con algo que no es `str` se lanza `TypeError`, pero ningún criterio de T-01 lo pide. El criterio 3 («cubren 'Ana', '' y '   '») tampoco incluye `' Ana '`, que sí exige el criterio 2. Además, «de solo espacios» admite dos lecturas: `'\t'` o `'\n'` dan `ValueError` con `strip()` y no lo dan con `strip(' ')`.
  **Cambio:** añadir el criterio «saludar(None) y saludar(3) lanzan TypeError». Que el criterio 3 cubra 'Ana', ' Ana ', '', '   ' y None. En la sección, escribir «vacío o solo de espacios en blanco (`str.isspace()`)» o «solo del carácter espacio», según lo que decida Pedro. **Estado:** resuelto
- **R-18** · `docs/specs/hito-1.tareas.yaml` § T-03 — viene de R-10. El criterio 1 pide que `nan` e `inf` lancen `ValueError` y que se acepte `int`, pero el criterio 4 (qué cubren los tests) solo enumera los valores que caen justo en medio. Nada dice qué pasa con un tipo que no es `int` ni `float` (`'2'`, `Decimal`, `None`), ni si `bool` cuenta como `int`. Dos implementaciones razonables darían `TypeError` o lo dejarían pasar.
  **Cambio:** que el criterio 4 cubra también `nan`, `inf`, `-inf` y un `int` (`redondear(3) == 3`). En la sección Redondeo, añadir «con otro tipo lanza `TypeError`», con lo que decida Pedro sobre `bool`. **Estado:** resuelto
- **R-19** · `docs/specs/hito-1.tareas.yaml` § T-04 — el criterio «resumen([1, 2, 4]) devuelve total 7 y media 2» también lo cumple una implementación que use el `round()` de Python en lugar de `redondear`, porque 2,33 no cae justo en medio. Ningún criterio comprueba que `resumen` use `redondear`, aunque la sección Resumen y `docs/diseno.md` lo exigen.
  **Cambio:** añadir un caso que caiga justo en medio, por ejemplo «resumen([2, 3]) devuelve media 3 o 2 según el modo decidido en T-03», y el criterio «resumen llama a redondear (los tests lo comprueban, por ejemplo con un doble de redondear)». **Estado:** resuelto
- **R-20** · `docs/specs/hito-1.md` § Redondeo — la decisión llega como un comentario en el issue, pero la especificación no dice que solo cuenta el de Pedro. Cualquiera que comente «Modo de redondeo: …» podría fijar el modo. Tampoco está cerrado el texto exacto: «… alejándose de cero» depende de cómo se lea la elipsis, y no se dice si se admite «+inf» en lugar de «+∞».
  **Cambio:** «Solo cuenta un comentario de Pedro; si hay varios, el último suyo. Los textos exactos son `Modo de redondeo: hacia +∞`, `Modo de redondeo: alejándose de cero` y `Modo de redondeo: hacia el par`; con cualquier otro texto, la sesión vuelve a escalar». **Estado:** resuelto

## Preguntas para Pedro

- **R-11** · `docs/specs/hito-1.tareas.yaml` § T-04 — se contradicen «agrupar no se implementa en este hito» y «el N.1 corrige V4»; no se sabe si el N.1 implementa `agrupar` o cambia la comprobación, ni si el hito puede cerrarse con V4 en rojo.
  **Cambio:** recomiendo que el N.1 corrija la comprobación, sustituyéndola por `uv run pytest tests/test_resumen.py`, sin implementar `agrupar`. **Estado:** resuelto

## Predicción de paradas

- **R-12** · `docs/specs/hito-1.tareas.yaml` § T-03 — la parada es la buscada, pero ningún documento dice cómo consta la respuesta de Pedro en el issue ni cómo se relanza.
  **Cambio:** ¿Se mantiene el escalado de T-03 como parada provocada y por qué vía y con qué texto exacto dejarás el modo? Recomiendo mantenerlo y fijar vía y texto. **Estado:** resuelto
- **R-13** · `docs/specs/hito-1.md` § Validación funcional — el N.1 parará al corregir V4 si no se define qué cambiar.
  **Cambio:** ¿Qué debe cambiar el N.1 para que V4 pase? Recomiendo sustituir el paso por `uv run pytest tests/test_resumen.py`. **Estado:** resuelto
- **R-14** · `docs/specs/hito-1.tareas.yaml` § T-01 — no se dice si el paquete `menairos_demo_h1` y la configuración de pytest ya existen.
  **Cambio:** ¿El paquete ya existe con pytest configurado? Recomiendo añadir a T-01 el criterio de crearlo si falta. **Estado:** resuelto
- **R-21** · `docs/specs/hito-1.tareas.yaml` § T-03 — según `docs/abiertas.md`, cuando un punto se resuelve se borra de allí y, «si es una decisión», va a un ADR. El modo de redondeo es una decisión, pero ningún criterio de T-03 dice si la tarea borra la entrada de `abiertas.md` ni si escribe un ADR. Es probable que la sesión pare a preguntarlo, o que borre la entrada sin que se le pida.
  **Cambio:** ¿T-03 borra la entrada de `abiertas.md` y escribe un ADR con el modo de redondeo? Recomiendo un criterio en T-03: «borra la entrada "Modo de redondeo de los valores justo en medio" de `docs/abiertas.md` y deja la decisión en su anexo y en `decisiones/T-03.yaml` con `decidido_por: pedro`; no hace falta ADR». Si se quiere el ADR, que el criterio lo diga. **Estado:** resuelto
- **R-22** · `docs/specs/hito-1.md` § Agrupar (el N.1) — el N.1 tiene que hacer pasar `aceptacion/test_agrupar.py` sin tocarlo. Sin embargo, la especificación de `agrupar` no da ni un ejemplo con valores y no dice qué pasa con valores no hashables. Además, el título del paso V4 («Los valores se cuentan por clave») no casa del todo con la definición («las veces que aparece cada valor»). Si la comprobación sembrada espera algo distinto (otra firma, un argumento de clave, `Counter`, un orden), el N.1 no puede cambiarla y parará.
  **Cambio:** ¿La sección Agrupar coincide exactamente con lo que espera `aceptacion/test_agrupar.py`? Recomiendo copiar a la especificación los ejemplos de esa comprobación (por ejemplo, `agrupar(['a', 'b', 'a']) == {'a': 2, 'b': 1}` y `agrupar([]) == {}`) y alinear el título de V4 («Se cuenta cuántas veces aparece cada valor»). **Estado:** resuelto
