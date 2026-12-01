"""Tests for the wordfreq tool (E1-S-1: counting, ordering, output)."""

from __future__ import annotations

import io
import os
import runpy
import sys
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

from wordfreq import count_texts, main, top_lines, tokenize


class TokenizeTest(unittest.TestCase):
    def test_runs_of_letters_digits_apostrophes(self):
        self.assertEqual(tokenize("it's 2019, ok?"), ["it's", "2019", "ok"])

    def test_punctuation_and_whitespace_split_words(self):
        self.assertEqual(tokenize("don't, don't; done"), ["don't", "don't", "done"])

    def test_empty_and_no_word_chars(self):
        self.assertEqual(tokenize(""), [])
        self.assertEqual(tokenize("... --- ___"), [])


class CountTest(unittest.TestCase):
    def test_case_insensitive_across_texts(self):
        counts = count_texts(["Dog dog CAT", "cat bird"])
        self.assertEqual(counts, Counter({"dog": 2, "cat": 2, "bird": 1}))


class TopLinesTest(unittest.TestCase):
    def test_highest_first_ties_alphabetical(self):
        counts = Counter({"b": 2, "a": 2, "c": 5})
        self.assertEqual(top_lines(counts, 10), ["5 c", "2 a", "2 b"])

    def test_top_limits_output(self):
        counts = Counter({"w%d" % i: 10 - i for i in range(6)})
        self.assertEqual(top_lines(counts, 3), ["10 w0", "9 w1", "8 w2"])

    def test_default_top_is_ten(self):
        counts = Counter({"w%02d" % i: 20 - i for i in range(14)})
        self.assertEqual(len(top_lines(counts, 10)), 10)
        self.assertEqual(top_lines(counts, 10)[-1], "11 w09")


class MainTest(unittest.TestCase):
    def _run_main(self, *argv: str) -> str:
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(list(argv)), 0)
        return out.getvalue()

    def test_two_files_counted_together(self):
        with tempfile.TemporaryDirectory() as tmp:
            one = os.path.join(tmp, "one.txt")
            two = os.path.join(tmp, "two.txt")
            Path(one).write_text("apple banana apple\n", encoding="utf-8")
            Path(two).write_text("Banana cherry\n", encoding="utf-8")
            out = self._run_main(one, two)
        self.assertEqual(out, "2 apple\n2 banana\n1 cherry\n")

    def test_top_flag_limits_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "words.txt")
            Path(path).write_text("a b a b c\n", encoding="utf-8")
            out = self._run_main(path, "--top", "1")
        self.assertEqual(out, "2 a\n")

    def test_default_top_is_ten(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "words.txt")
            text = " ".join("w%02d" % i for i in range(12))
            Path(path).write_text(text, encoding="utf-8")
            out = self._run_main(path)
        self.assertEqual(len(out.splitlines()), 10)

    def test_no_files_reads_standard_input(self):
        out = io.StringIO()
        with mock.patch("sys.stdin", io.StringIO("dog dog cat\n")), redirect_stdout(out):
            self.assertEqual(main([]), 0)
        self.assertEqual(out.getvalue(), "2 dog\n1 cat\n")

    def test_stdin_matches_file_counting_and_ordering(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "words.txt")
            Path(path).write_text("b b a a a c\n", encoding="utf-8")
            out_file = io.StringIO()
            with redirect_stdout(out_file):
                main([path])
        out_stdin = io.StringIO()
        with mock.patch("sys.stdin", io.StringIO("b b a a a c\n")), redirect_stdout(out_stdin):
            main([])
        self.assertEqual(out_stdin.getvalue(), out_file.getvalue())

    def test_unreadable_file_one_stderr_line_exit_2(self):
        missing = os.path.join(
            tempfile.mkdtemp(), "no-such-file.txt"
        )
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(main([missing]), 2)
        lines = err.getvalue().splitlines()
        self.assertEqual(len(lines), 1)
        self.assertIn(missing, lines[0])

    def test_top_zero_is_a_usage_error_exit_2(self):
        with self.assertRaises(SystemExit) as ctx:
            main(["--top", "0"])
        self.assertEqual(ctx.exception.code, 2)

    def test_top_negative_is_a_usage_error_exit_2(self):
        with self.assertRaises(SystemExit) as ctx:
            main(["--top", "-1"])
        self.assertEqual(ctx.exception.code, 2)

    def test_top_not_an_integer_is_a_usage_error_exit_2(self):
        with self.assertRaises(SystemExit) as ctx:
            main(["--top", "abc"])
        self.assertEqual(ctx.exception.code, 2)

    def test_module_entry_point(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "words.txt")
            Path(path).write_text("dog dog cat\n", encoding="utf-8")
            argv = sys.argv
            sys.argv = ["wordfreq", path]
            out = io.StringIO()
            code = None
            try:
                with redirect_stdout(out):
                    code = runpy.run_module("wordfreq", run_name="__main__")
            except SystemExit as exc:
                code = exc.code
            finally:
                sys.argv = argv
        self.assertIs(code, 0)
        self.assertEqual(out.getvalue(), "2 dog\n1 cat\n")


if __name__ == "__main__":
    unittest.main()
