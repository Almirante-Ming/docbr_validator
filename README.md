# cpf-br

Validate and generate Brazilian CPF numbers. Pure Python, no dependencies.
A small reimplementation of the CPF part of
[validate-docbr](https://github.com/alvarofpp/validate-docbr).

Valida e gera números de CPF. Python puro, sem dependências.

```python
from cpf_br import validate, generate, generate_invalid, check_digits, format_cpf

validate('529.982.247-25')   # True
validate('52998224724')      # False (dígito verificador errado)
generate()                   # '83651245106' (dígitos válidos)
generate(mask=True)          # '836.512.451-06'
generate_invalid()           # 11 dígitos com verificadores errados de propósito
check_digits('529982247')    # '25'
format_cpf('52998224725')    # '529.982.247-25'
```

- Only ASCII digits `0-9` count; dots, a dash and spaces are ignored; any
  other character makes the CPF invalid. All-equal numbers are invalid.
- `generate()` can produce a number that belongs to a real person. Use it in
  tests, never as someone's stand-in CPF. For a placeholder that can never
  be real, use `generate_invalid()`.

## Use as a git submodule

The repository root is the package:

```bash
git submodule add https://github.com/Almirante-Ming/cpf-br.git path/to/cpf_br
```

## Tests

```bash
cd .. && python -m unittest cpf_br.tests.test_cpf
```

MIT license.
