"""Summary of a list of numbers: total and mean."""

from collections.abc import Sequence

from menairos_demo_h1.redondeo import redondear


def resumen(valores: Sequence[int | float]) -> dict[str, int]:
    """Return ``{"total": ..., "media": ...}``, both rounded with ``redondear``.

    ``total`` is the sum and ``media`` the arithmetic mean. Ties follow the mode chosen
    in T-03 (to even), because the rounding is delegated to ``redondear`` and never
    done with ``round()`` here. An empty sequence gives ``total`` 0 and ``media`` 0
    without calling ``redondear`` (there is no mean to divide).

    The elements are not checked one by one: ``sum`` adds them (a ``bool`` counts as 0
    or 1, a ``str`` makes ``sum`` raise ``TypeError``) and only the total and the mean
    reach ``redondear``, which raises as it comes (``ValueError`` with ``nan`` or
    ``inf``, also when finite floats add up to ``inf``).

    The mean is a ``float`` division, because ``redondear`` takes only ``int`` and
    ``float``: with a total beyond 2**53 it is not exact, and beyond about 1.8e308 the
    division raises ``OverflowError``.
    """
    if len(valores) == 0:
        return {"total": 0, "media": 0}
    total = sum(valores)
    return {"total": redondear(total), "media": redondear(total / len(valores))}
