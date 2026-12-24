"""Automated tests for the Text Document Analyzer (Python standard library)."""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from word_counter import Program, TextAnalyzer, main


class TextAnalyzerTests(unittest.TestCase):
    def test_words_are_lowercase_and_punctuation_is_removed(self):
        self.assertEqual(TextAnalyzer("Hello, PYTHON!").words, ["hello", "python"])

    def test_extra_whitespace_is_ignored_between_words(self):
        self.assertEqual(TextAnalyzer("  one   two\tthree  ").words,
                         ["one", "two", "three"])

    def test_punctuation_only_input_has_no_words(self):
        self.assertEqual(TextAnalyzer("... !!! ,,,").words, [])

    def test_repeated_words_are_counted(self):
        self.assertEqual(TextAnalyzer("cat cat dog").count_words(),
                         {"cat": 2, "dog": 1})

    def test_unique_count_matches_dictionary_size(self):
        self.assertEqual(len(TextAnalyzer("a b a").count_words()), 2)

    def test_search_ignores_case(self):
        self.assertEqual(TextAnalyzer("Python python").search("PYTHON"), 2)

    def test_search_ignores_surrounding_spaces_and_punctuation(self):
        self.assertEqual(TextAnalyzer("hello hello").search("  Hello!  "), 2)

    def test_search_returns_zero_for_missing_word(self):
        self.assertEqual(TextAnalyzer("hello").search("missing"), 0)

    def test_longest_word_is_reported(self):
        output = io.StringIO()
        with redirect_stdout(output):
            TextAnalyzer("short longest").report()
        self.assertIn("Longest word: longest", output.getvalue())

    def test_report_shows_top_three_words_in_frequency_order(self):
        output = io.StringIO()
        with redirect_stdout(output):
            TextAnalyzer("red blue red green red blue yellow").report()
        report = output.getvalue()
        self.assertIn("red ### 3", report)
        self.assertIn("blue ## 2", report)
        self.assertLess(report.index("red ### 3"), report.index("blue ## 2"))
        self.assertLess(report.index("blue ## 2"), report.index("green # 1"))
        self.assertNotIn("yellow # 1", report)

    def test_report_handles_empty_words_without_crashing(self):
        output = io.StringIO()
        with redirect_stdout(output):
            TextAnalyzer("...   !!!").report()
        self.assertIn("Longest word: N/A", output.getvalue())

    def test_text_analyzer_inherits_program_welcome(self):
        self.assertTrue(issubclass(TextAnalyzer, Program))
        output = io.StringIO()
        with redirect_stdout(output):
            TextAnalyzer("hello").welcome()
        self.assertIn("TEXT DOCUMENT ANALYZER", output.getvalue())

    def test_main_displays_results_and_search_count(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["I love Python and Python loves me", "python"]):
            with redirect_stdout(output):
                main()
        result = output.getvalue()
        self.assertIn("Characters  : 33", result)
        self.assertIn("Words       : 7", result)
        self.assertIn("Unique words: 6", result)
        self.assertIn("Found: 2", result)
        self.assertIn("\n\nFound: 2", result)

    def test_main_rejects_blank_or_punctuation_only_text(self):
        for text in ("", "   ", "!!!"):
            output = io.StringIO()
            with self.subTest(text=text), patch("builtins.input", return_value=text):
                with redirect_stdout(output):
                    main()
            self.assertIn("Please type some text!", output.getvalue())

    def test_main_handles_end_of_input(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=EOFError):
            with redirect_stdout(output):
                main()
        self.assertIn("Please type some text!", output.getvalue())

    def test_main_handles_keyboard_interrupt(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=KeyboardInterrupt):
            with redirect_stdout(output):
                main()
        self.assertIn("Please type some text!", output.getvalue())


if __name__ == "__main__":
    unittest.main(verbosity=2)
