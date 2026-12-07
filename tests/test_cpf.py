import unittest

from docbr_validator import check_digits, digits, format_cpf, generate, generate_invalid, validate


class ValidateTests(unittest.TestCase):
    def test_known_valid(self):
        for cpf in ('52998224725', '529.982.247-25', '111.444.777-35', ' 11144477735 '):
            self.assertTrue(validate(cpf), cpf)

    def test_wrong_check_digits(self):
        for cpf in ('52998224724', '529.982.247-35', '11144477736'):
            self.assertFalse(validate(cpf), cpf)

    def test_all_equal_digits(self):
        for d in '0123456789':
            self.assertFalse(validate(d * 11))

    def test_wrong_length_and_empty(self):
        for cpf in ('', None, '5299822472', '529982247250', 'abc'):
            self.assertFalse(validate(cpf), cpf)

    def test_rejects_non_ascii_digits_and_letters(self):
        for cpf in ('5299822472¹', '٥٢٩٩٨٢٢٤٧٢٥', '529.982.247-2a', 'FICT52998224725'):
            self.assertFalse(validate(cpf), cpf)


class GenerateTests(unittest.TestCase):
    def test_generate_is_valid(self):
        for _ in range(1000):
            cpf = generate()
            self.assertEqual(len(cpf), 11)
            self.assertTrue(cpf.isdigit())
            self.assertTrue(validate(cpf))

    def test_generate_masked(self):
        cpf = generate(mask=True)
        self.assertRegex(cpf, r'^\d{3}\.\d{3}\.\d{3}-\d{2}$')
        self.assertTrue(validate(cpf))

    def test_generate_invalid_is_never_valid(self):
        for _ in range(1000):
            cpf = generate_invalid()
            self.assertEqual(len(cpf), 11)
            self.assertTrue(cpf.isdigit())
            self.assertNotEqual(cpf, cpf[0] * 11)
            self.assertFalse(validate(cpf))

    def test_seeded_rng_is_reproducible(self):
        import random
        self.assertEqual(generate(rng=random.Random(3)), generate(rng=random.Random(3)))
        self.assertTrue(validate(generate(rng=random.Random(3))))

    def test_check_digits(self):
        self.assertEqual(check_digits('123456789'), '09')
        self.assertEqual(check_digits('529982247'), '25')
        with self.assertRaises(ValueError):
            check_digits('12345678')


class HelperTests(unittest.TestCase):
    def test_digits_ascii_only(self):
        self.assertEqual(digits('529.982.247-25'), '52998224725')
        self.assertEqual(digits('¹٥2'), '2')

    def test_format(self):
        self.assertEqual(format_cpf('52998224725'), '529.982.247-25')
        with self.assertRaises(ValueError):
            format_cpf('123')


if __name__ == '__main__':
    unittest.main()
