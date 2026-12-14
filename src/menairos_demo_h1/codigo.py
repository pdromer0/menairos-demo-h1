"""Access code validation."""

import re

# Explicit ASCII ranges, no flags: \d, \w, isalnum() or IGNORECASE would accept
# non-ASCII characters such as "²", "É", "٣" or the Kelvin sign.
_CODE_PATTERN = re.compile(r"[A-Z0-9]{8}")


def es_codigo_valido(codigo: object) -> bool:
    """Return ``True`` only if ``codigo`` is 8 ASCII characters from ``A-Z``/``0-9``.

    Any other input (empty string, lowercase, symbols, non-ASCII characters, a
    trailing newline or a value that is not a ``str``) returns ``False``. It never
    raises.
    """
    # type() gives the real type and never raises. isinstance() trusts a spoofed
    # __class__ (e.g. Mock(spec=str)) and can raise if reading __class__ raises, so it
    # only runs once the real type is a str; it stays for pyright's type narrowing.
    if not issubclass(type(codigo), str) or not isinstance(codigo, str):
        return False
    # fullmatch, not match(...$): "$" also matches before a trailing newline.
    return _CODE_PATTERN.fullmatch(codigo) is not None
