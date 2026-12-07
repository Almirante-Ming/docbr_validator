# docbr_validator

Validate and generate Brazilian CPF and CNPJ numbers (including the
alphanumeric CNPJ issued from July 2026). Pure Python, no dependencies.
A small reimplementation of the CPF part of
[validate-docbr](https://github.com/alvarofpp/validate-docbr).

Valida e gera CPF e CNPJ (inclusive o CNPJ alfanumérico, a partir de julho
de 2026). Python puro, sem dependências.

```python
from docbr_validator import validate, generate, generate_invalid, check_digits, format_cpf

validate('529.982.247-25')   # True
validate('52998224724')      # False (dígito verificador errado)
generate()                   # '83651245106' (dígitos válidos)
generate(mask=True)          # '836.512.451-06'
generate_invalid()           # 11 dígitos com verificadores errados de propósito
check_digits('529982247')    # '25'
format_cpf('52998224725')    # '529.982.247-25'
generate(rng=random.Random(1))  # PRNG semeável (testes reproduzíveis)
```

### CNPJ

```python
from docbr_validator import cnpj

cnpj.validate('11.222.333/0001-81')    # True (numérico)
cnpj.validate('12.ABC.345/01DE-35')    # True (alfanumérico)
cnpj.check_digits('12ABC34501DE')      # '35'
cnpj.generate()                        # numérico
cnpj.generate(alphanumeric=True)       # 12 caracteres 0-9/A-Z + 2 dígitos
cnpj.format_cnpj('12abc34501de35')     # '12.ABC.345/01DE-35'
```

Alphanumeric rule (IN RFB 2.229/2024): each of the first 12 characters is
worth `ord(c) - 48` (digits keep their value, A=17 … Z=42); same mod-11
weights; check digits stay numeric. Every numeric CNPJ remains valid.

- Only ASCII digits `0-9` count; dots, a dash and spaces are ignored; any
  other character makes the CPF invalid. All-equal numbers are invalid.
- `generate()` can produce a number that belongs to a real person. Use it in
  tests, never as someone's stand-in CPF. For a placeholder that can never
  be real, use `generate_invalid()`.

## Use as a git submodule

The repository root is the package:

```bash
git submodule add https://github.com/Almirante-Ming/docbr_validator.git path/to/docbr_validator
```

## Tests

```bash
cd .. && python -m unittest docbr_validator.tests.test_cpf docbr_validator.tests.test_cnpj
```

MIT license.
