"""Rounding to the nearest integer, ties to even."""

import math


def redondear(valor: int | float) -> int:
    """Return the ``int`` nearest to ``valor``; exact halves go to the even integer.

    The tie rule is the one Pedro chose in the T-03 issue ("hacia el par"):
    2.5 -> 2, 3.5 -> 4, -0.5 -> 0, -2.5 -> -2.

    Raises ``TypeError`` if ``valor`` is not an ``int`` or a ``float`` (``bool`` is
    rejected even though it subclasses ``int``) and ``ValueError`` if it is ``nan``
    or infinite.
    """
    # bool is an int subclass, so it has to be rejected before the isinstance check.
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise TypeError(
            f"redondear espera un int o un float, no {type(valor).__name__}"
        )
    # Only floats can be nan/inf; math.isfinite(10**400) would overflow on a big int.
    if isinstance(valor, float) and not math.isfinite(valor):
        raise ValueError(f"redondear no admite {valor}")
    # round() with no ndigits rounds half to even and always returns an int.
    return round(valor)
