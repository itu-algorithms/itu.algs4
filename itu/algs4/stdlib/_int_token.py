"""Parse integer tokens using the decimal format of Java algs4's US-locale Scanner."""

import re
from unicodedata import decimal

_DECIMAL_TOKEN = re.compile(r"[+-]?(?:\d+|(?!0)\d{1,3}(?:,\d{3})+)")


def parse_int_token(token: str) -> int:
    if _DECIMAL_TOKEN.fullmatch(token) is None or any(ord(char) > 0xFFFF for char in token):
        raise ValueError(f"Invalid decimal integer: {token!r}")

    digits = token.lstrip("+-").replace(",", "")
    # Drop leading zeroes before conversion so the 32-bit range governs length.
    significant = "".join(str(decimal(digit)) for digit in digits).lstrip("0")
    if len(significant) > 10:
        raise ValueError(f"Integer outside signed 32-bit range: {token!r}")
    value = int(significant or "0")
    if token.startswith("-"):
        value = -value
    if not -(2**31) <= value < 2**31:
        raise ValueError(f"Integer outside signed 32-bit range: {token!r}")
    return value
