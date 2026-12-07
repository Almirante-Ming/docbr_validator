"""CNPJ check digits, numeric and alphanumeric.

From July 2026 the Receita Federal issues alphanumeric CNPJs (IN RFB
2.229/2024): the first 12 characters may be 0-9 or A-Z, the last 2 (check
digits) stay numeric. Each character is worth `ord(char) - 48` (digits keep
their value, A=17 ... Z=42), and the mod-11 weights are unchanged, so every
numeric CNPJ remains valid. Lowercase input is accepted and uppercased.
"""
import random
import re

__all__ = ['check_digits', 'clean', 'format_cnpj', 'generate', 'validate']

_ALNUM = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
_BASE = re.compile(r'^[0-9A-Z]{12}$')
_FULL = re.compile(r'^[0-9A-Z]{12}[0-9]{2}$')
_ALLOWED_PUNCTUATION = frozenset('./- ')
_W1 = (5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)
_W2 = (6,) + _W1
_rng = random.SystemRandom()


def clean(value):
    """Uppercase, punctuation (. / - space) removed. Other characters are
    kept, so `validate` can refuse them."""
    return ''.join(ch for ch in str(value or '').upper() if ch not in _ALLOWED_PUNCTUATION)


def _digit(base, weights):
    rest = sum((ord(ch) - 48) * w for ch, w in zip(base, weights)) % 11
    return '0' if rest < 2 else str(11 - rest)


def check_digits(base12):
    base12 = str(base12).upper()
    if not _BASE.match(base12):
        raise ValueError('base must be 12 characters 0-9/A-Z')
    first = _digit(base12, _W1)
    return first + _digit(base12 + first, _W2)


def validate(value):
    number = clean(value)
    if not _FULL.match(number) or number == number[0] * 14:
        return False
    return check_digits(number[:12]) == number[12:]


def format_cnpj(value):
    number = clean(value)
    if not _FULL.match(number):
        raise ValueError('a CNPJ has 14 characters')
    return f'{number[:2]}.{number[2:5]}.{number[5:8]}/{number[8:12]}-{number[12:]}'


def generate(mask=False, alphanumeric=False, rng=None):
    """A random CNPJ with valid check digits (numeric by default)."""
    rng = rng or _rng
    alphabet = _ALNUM if alphanumeric else _ALNUM[:10]
    while True:
        base = ''.join(rng.choice(alphabet) for _ in range(12))
        if base != base[0] * 12:
            break
    number = base + check_digits(base)
    return format_cnpj(number) if mask else number
