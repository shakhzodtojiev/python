import unittest

from examples.string_methods import kebab_case, snake_case
from tests.run_example import run_example


class FileNameTests(unittest.TestCase):
    def test_kebab_case_joins_words_with_hyphens(self):
        self.assertEqual(kebab_case("Python Uzbek Resources"), "python-uzbek-resources")

    def test_snake_case_joins_words_with_underscores(self):
        self.assertEqual(snake_case("Domain to IP"), "domain_to_ip")

    def test_changes_one_style_into_the_other(self):
        self.assertEqual(kebab_case("domain_to_ip"), "domain-to-ip")
        self.assertEqual(snake_case("python-uzbek-resources"), "python_uzbek_resources")

    def test_drops_the_apostrophes_used_in_uzbek(self):
        for title in ["O'rganish rejasi", "Oʻrganish rejasi", "O‘rganish rejasi"]:
            with self.subTest(title=title):
                self.assertEqual(kebab_case(title), "organish-rejasi")

    def test_drops_a_word_made_only_of_symbols(self):
        self.assertEqual(kebab_case("Python & Rust"), "python-rust")


class ProgramTests(unittest.TestCase):
    def test_title_without_english_letters_gives_a_message(self):
        result = run_example("string_methods.py", "Ўрганиш режаси")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertNotIn("Traceback", result.stderr)
