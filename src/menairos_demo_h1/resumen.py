"""Summary of a list of numbers: total and mean."""

from collections.abc import Sequence

from menairos_demo_h1.redondeo import redondear


def resumen(valores: Sequence[int | float]) -> dict[str, int]:
    """Return ``{"total": ..., "media": ...}``, both rounded with ``redondear``.

    ``total`` is the sum and ``media`` the arithmetic mean. Ties follow the mode chosen
    in T-03 (to even), because the rounding is delegated to ``redondear`` and never
    done with ``round()`` here. An empty sequence gives ``total`` 0 and ``media`` 0
    without calling ``redondear`` (there is no mean to divide).

    Anything ``redondear`` rejects (``nan``, ``inf``, a ``bool`` total...) is raised
    as it comes.
    """
    if len(valores) == 0:
        return {"total": 0, "media": 0}
    total = sum(valores)
    return {"total": redondear(total), "media": redondear(total / len(valores))}
