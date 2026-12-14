# Revisión del hito 1 — Utilidades de texto y números

> **Estado:** 2026-12-14, ronda 1. La escribe el revisor de `/validar-spec`.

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
