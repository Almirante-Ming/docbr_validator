import random
import unittest

from docbr_validator import cnpj


class CnpjValidateTests(unittest.TestCase):
    def test_numeric_and_alphanumeric_examples(self):
        for value in ('11.222.333/0001-81', '11222333000181', '12.ABC.345/01DE-35',
                      '12ABC34501DE35', '12abc34501de35', ' 12.ABC.345/01DE-35 '):
            self.assertTrue(cnpj.validate(value), value)

    def test_wrong_check_digits(self):
        for value in ('11222333000182', '12ABC34501DE36', '12ABC34501DF35'):
            self.assertFalse(cnpj.validate(value), value)

    def test_check_digits_are_numeric_only(self):
        self.assertFalse(cnpj.validate('12ABC34501DE3A'))

    def test_bad_shapes(self):
        for value in ('', None, '1122233300018', '112223330001811', '00000000000000',
                      '12ABC34501D!35', '12ÁBC34501DE35', '1222333000¹81'):
            self.assertFalse(cnpj.validate(value), value)

    def test_check_digits(self):
        self.assertEqual(cnpj.check_digits('12ABC34501DE'), '35')
        self.assertEqual(cnpj.check_digits('112223330001'), '81')
        with self.assertRaises(ValueError):
            cnpj.check_digits('12ABC34501D')


class CnpjGenerateTests(unittest.TestCase):
    def test_generate_numeric(self):
        for _ in range(500):
            value = cnpj.generate()
            self.assertTrue(value.isdigit() and len(value) == 14)
            self.assertTrue(cnpj.validate(value))

    def test_generate_alphanumeric(self):
        seen_letter = False
        for _ in range(500):
            value = cnpj.generate(alphanumeric=True)
            self.assertEqual(len(value), 14)
            self.assertTrue(value[-2:].isdigit())
            self.assertTrue(cnpj.validate(value))
            seen_letter |= any(c.isalpha() for c in value)
        self.assertTrue(seen_letter)

    def test_seeded_rng_is_reproducible(self):
        self.assertEqual(cnpj.generate(rng=random.Random(7)), cnpj.generate(rng=random.Random(7)))

    def test_format(self):
        self.assertEqual(cnpj.format_cnpj('12abc34501de35'), '12.ABC.345/01DE-35')
        self.assertEqual(cnpj.generate(mask=True, rng=random.Random(1))[2], '.')
