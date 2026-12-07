import unittest

from slugify import ENGLISH_SYMBOLS, PRE_TRANSLATIONS, slugify


class TestEnglishSymbols(unittest.TestCase):

    def test_symbols_become_words(self):
        cases = {
            'Coffee & Tea 50% Off': 'coffee-and-tea-50-percent-off',
            'R&D': 'r-and-d',
            'Tom &amp; Jerry': 'tom-and-jerry',
            'Meet me @ 5': 'meet-me-at-5',
            'Salt+Pepper': 'salt-plus-pepper',
            '100%': '100-percent',
        }
        for algorithm in ('legacy', 'modern'):
            for text, expected in cases.items():
                with self.subTest(algorithm=algorithm, text=text):
                    self.assertEqual(
                        slugify(text, replacements=ENGLISH_SYMBOLS, algorithm=algorithm), expected)

    def test_custom_separator(self):
        self.assertEqual(slugify('A & B', replacements=ENGLISH_SYMBOLS, separator='_'), 'a_and_b')

    def test_default_output_is_unchanged(self):
        self.assertEqual(slugify('Coffee & Tea 50% Off'), 'coffee-tea-50-off')
        for rule in ENGLISH_SYMBOLS:
            self.assertNotIn(rule, PRE_TRANSLATIONS)


if __name__ == '__main__':
    unittest.main()
