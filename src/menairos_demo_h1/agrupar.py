"""Count how many times each value appears."""

from collections.abc import Hashable, Iterable


def agrupar[T: Hashable](valores: Iterable[T]) -> dict[T, int]:
    """Return a new ``dict`` with the number of times each value of ``valores`` appears.

    ``agrupar(["a", "b", "a"])`` gives ``{"a": 2, "b": 1}`` and ``agrupar([])`` gives
    ``{}``. The keys come in order of first appearance. ``valores`` is read once, so any
    iterable works (a generator, a ``str`` counts its characters).

    Values are compared as dictionary keys are: ``1``, ``1.0`` and ``True`` are the same
    key (the first one seen is kept). A value that is not hashable raises ``TypeError``,
    and so does something that is not iterable.
    """
    recuentos: dict[T, int] = {}
    for valor in valores:
        recuentos[valor] = recuentos.get(valor, 0) + 1
    return recuentos
