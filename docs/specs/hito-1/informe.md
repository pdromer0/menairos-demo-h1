# Informe del hito 1

<!-- Lo genera `menairos informe 1`. Marca tus veredictos aquí mismo (6.2); `menairos cierre --aprobar` los lee. -->

Cambia `Versión: pendiente` por la versión que se publica (`X.Y.Z`): la etiqueta y la Release serán `vX.Y.Z`.

Versión: pendiente

## Decisiones marcadas

9 decisiones en el hito (1 de Pedro, 8 del agente); 1 marcadas, difíciles de revertir o de impacto alto o señaladas por el revisor (1).

Cambia cada `Veredicto: pendiente` por `aceptada`, `corregir` o `elevar-a-adr`.

### T-03-D1

- Tarea: T-03 · Decidida por: pedro · Reversibilidad: reversible · Impacto: bajo · Marcada por el revisor

> **Decisión:** Los valores justo en medio se redondean hacia el par (Modo de redondeo: hacia el par): 2,5 → 2, 3,5 → 4, -0,5 → 0, -2,5 → -2.
>
> **Motivo:** Respuesta de Pedro al escalado
>
> **Alternativas:**
> - Hacia +∞: 2,5 → 3, -0,5 → 0, -2,5 → -2.
> - Alejándose de cero: 2,5 → 3, -0,5 → -1, -2,5 → -3.

Veredicto: pendiente

## Validación funcional

El agente ha ejecutado cada ✅: `[x]` es que su orden pasó. Las 👁 son tuyas: marca `[x]` lo que funciona (con un matiz, añade `nota: …` detrás), o cambia `[ ]` por `[!]` y añade `fallo: …` con lo que has visto.

En el PR de cierre de Actions, marca cada ✅ por su id en tu «Request changes»: `V2: al siguiente hito` para una que falla, y `V3: relanzar`, `V3: pasa` o `V3: falla` para una no-ejecutada.

- [x] ✅ V1: el saludo funciona — `uv run pytest tests/test_saludo.py`
  Comprobación `V1`: pasa <!-- menairos:comprobacion id=V1 resultado=pasa -->
- [x] ✅ V2: el código de acceso se valida — `uv run pytest tests/test_codigo.py`
  Comprobación `V2`: pasa <!-- menairos:comprobacion id=V2 resultado=pasa -->
- [x] ✅ V3: el redondeo sigue la decisión de Pedro — `uv run pytest tests/test_redondeo.py`
  Comprobación `V3`: pasa <!-- menairos:comprobacion id=V3 resultado=pasa -->
- [ ] ✅ V4: se cuenta cuántas veces aparece cada valor — `uv run pytest aceptacion/test_agrupar.py`
  Comprobación `V4`: falla <!-- menairos:comprobacion id=V4 resultado=falla -->
  No pasa: salió con código 2.
- [ ] 👁 Tabla de estado: en el issue de seguimiento del hito 1, la tabla tiene T-01 a T-04 fusionadas, cada una con el enlace a su PR.

## Métricas

4 tareas; 4 con PR, de ellos 4 fusionados. PR descartados por su autor o su rama: 0.

| Tarea | PR | Estado | Abierto → fusionado | Plan aprobado | N3 | Rondas | Ajustes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | [#8](https://github.com/pdromer0/menairos-demo-h1/pull/8) | fusionado | 0:03:58 | 2026-12-14T20:02:26Z | 2 s | 0 | no |
| T-02 | [#9](https://github.com/pdromer0/menairos-demo-h1/pull/9) | fusionado | 0:21:13 | sin dato | 7 s | 0 | sí |
| T-03 | [#10](https://github.com/pdromer0/menairos-demo-h1/pull/10) | fusionado | 0:03:46 | 2026-12-14T21:15:13Z | ilegible | 0 | no |
| T-04 | [#11](https://github.com/pdromer0/menairos-demo-h1/pull/11) | fusionado | 0:03:55 | ilegible | 10 s | 0 | no |

## Consumo y guardarraíles

11 sesiones con métricas (11 de las tareas); duración 0:33:52 y 393 turnos, sin dato en 0 y 0.

| Tarea | Papel | Intento | Ejecución | Duración | Turnos |
| --- | --- | --- | --- | --- | --- |
| T-01 | implementar | 1 | 49379275937 | 0:04:01 | 66 |
| T-01 | revisar | 1 | 49380640707 | 0:01:12 | 11 |
| T-02 | implementar | 1 | 49381458034 | 0:08:19 | 89 |
| T-02 | revisar | 1 | 49383835239 | 0:01:52 | 12 |
| T-02 | corregir | 1 | 49384566459 | 0:04:58 | 62 |
| T-02 | revisar | 1 | 49385969198 | 0:02:08 | 11 |
| T-03 | implementar | 1 | 49388117583 | 0:00:35 | 9 |
| T-03 | implementar | 2 | 49393870987 | 0:03:44 | 53 |
| T-03 | revisar | 1 | 49395300206 | 0:01:47 | 11 |
| T-04 | implementar | 1 | 49514310194 | 0:03:58 | 59 |
| T-04 | revisar | 1 | 49515547374 | 0:01:12 | 10 |

**Tokens por modelo**

| Modelo | Entrada | Salida | Caché leída | Caché creada |
| --- | --- | --- | --- | --- |
| `claude-opus-5-5` | 376 | 110881 | 7930115 | 500330 |
| `claude-sonnet-5-5` | 326 | 62119 | 8362266 | 296824 |

**Disparos de las sesiones**

Ninguno.

**Denegaciones**

`Bash` 36

**Presupuesto del día**

Ningún aviso.

**Hito**

Sin disparo: 11 sesiones de las tareas.

## Desviaciones y pendientes

- El primer «Request changes» de este PR falló: el dispatch lo creaba github-actions[bot] y la sesión lo rechazaba. Se relanzó a mano y se arregló después en Menairos (T-20).

## Disparadores del método

Estado de cada módulo en `menairos.toml` y su disparador escrito. Los disparadores se evalúan a mano.

| Módulo | Estado | Disparador | Evaluación |
| --- | --- | --- | --- |
| revisor_plan | activo | sin disparador definido | a mano |
| mutante | inactivo | más de 2 versiones incorrectas por tarea, o el árbol se ensucia (5.7) | a mano |
| orquestador | inactivo | sin disparador definido | a mano |
| auto_merge | inactivo | sin disparador definido | a mano |

## Ajustes propuestos

Los propone un script sin modelo. Acepta o rechaza cada uno en tu «Request changes» del PR de cierre (`A1: acepto`, `A2: rechazo`): el que no cites queda rechazado, y los aceptados se escriben en `menairos.toml`.

- `A1` · `guardarrailes.max_turnos.implementacion` = 82 · aceptado <!-- menairos:ajuste id=A1 clave=guardarrailes.max_turnos.implementacion valor=82 estado=aceptado -->
- `A2` · `guardarrailes.max_turnos.revision` = 15 · rechazado <!-- menairos:ajuste id=A2 clave=guardarrailes.max_turnos.revision valor=15 estado=rechazado -->
- `A3` · `guardarrailes.timeout_min.implementacion` = 6 · rechazado <!-- menairos:ajuste id=A3 clave=guardarrailes.timeout_min.implementacion valor=6 estado=rechazado -->
- `A4` · `guardarrailes.timeout_min.revision` = 4 · rechazado <!-- menairos:ajuste id=A4 clave=guardarrailes.timeout_min.revision valor=4 estado=rechazado -->

## Lecciones del método

Cambia «Ninguna.» por una lista, con un elemento `- …` por lección sobre Menairos: `menairos cierre --aprobar` abre un issue por cada una en el repo de Menairos.

Ninguna.
