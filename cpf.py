"""CPF (Cadastro de Pessoas Fisicas) check digits: validate and generate.

Reimplementation of the CPF part of validate-docbr (alvarofpp/validate-docbr,
MIT) -- same algorithm, no code copied, no dependencies.

Only ASCII digits 0-9 count. `str.isdigit()` would accept superscripts ('¹')
and digits of other scripts ('٥'), which break `int()` or slip past
duplicate checks that compare digit strings.
"""
import random
import re

__all__ = ['check_digits', 'digits', 'format_cpf', 'generate', 'generate_invalid', 'validate']

_NOT_ASCII_DIGIT = re.compile(r'[^0-9]')
_ALLOWED = frozenset('0123456789.- ')
_rng = random.SystemRandom()


def digits(value):
    """Only the ASCII digits 0-9 of `value` (None -> '')."""
    return _NOT_ASCII_DIGIT.sub('', str(value or ''))


def _digit(base, first_weight):
    total = sum(int(d) * w for d, w in zip(base, range(first_weight, 1, -1)))
    rest = (total * 10) % 11
    return 0 if rest == 10 else rest


def check_digits(base9):
    """The two check digits for the first 9 digits, as a 2-char string."""
    base9 = str(base9)
    if len(base9) != 9 or digits(base9) != base9:
        raise ValueError('base must be exactly 9 ASCII digits')
    first = _digit(base9, 10)
    second = _digit(base9 + str(first), 11)
    return f'{first}{second}'


def validate(value):
    """True if `value` is a CPF with correct check digits.

    Dots, a dash and spaces are accepted and ignored; any other character
    (letters, non-ASCII digits) makes it invalid. All-equal sequences
    (000.000.000-00 ...) are invalid even though their digits check.
    """
    raw = str(value or '')
    if not raw or any(ch not in _ALLOWED for ch in raw):
        return False
    number = digits(raw)
    if len(number) != 11 or number == number[0] * 11:
        return False
    return check_digits(number[:9]) == number[9:]


def format_cpf(value):
    """'52998224725' -> '529.982.247-25'."""
    number = digits(value)
    if len(number) != 11:
        raise ValueError('a CPF has 11 digits')
    return f'{number[:3]}.{number[3:6]}.{number[6:9]}-{number[9:]}'


def _base(rng=None):
    rng = rng or _rng
    while True:
        base = ''.join(str(rng.randrange(10)) for _ in range(9))
        if base != base[0] * 9:
            return base


def generate(mask=False, rng=None):
    """A random CPF with valid check digits.

    Warning: any valid number may belong to a real person. `rng` is any
    object with `randrange` (default: `random.SystemRandom`).
    """
    base = _base(rng)
    number = base + check_digits(base)
    return format_cpf(number) if mask else number


def generate_invalid(rng=None):
    """A random 11-digit number whose check digits are wrong on purpose
    (each correct digit + 1, mod 10), so it can never be anyone's CPF.
    Useful as a recognizable placeholder."""
    base = _base(rng)
    good = check_digits(base)
    bad = ''.join(str((int(d) + 1) % 10) for d in good)
    return base + bad
