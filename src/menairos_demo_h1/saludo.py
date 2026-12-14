"""Greeting helper."""


def saludar(nombre: str) -> str:
    """Return ``"Hola, {nombre}."`` with the name exactly as given (no trimming).

    Raises:
        TypeError: if ``nombre`` is not a ``str`` (``bool`` and other types included).
        ValueError: if ``nombre`` is empty or only whitespace (``str.isspace()``).
    """
    if not isinstance(nombre, str):
        raise TypeError(f"nombre must be str, not {type(nombre).__name__}")
    if nombre == "" or nombre.isspace():
        raise ValueError("nombre must not be empty or blank")
    return f"Hola, {nombre}."
