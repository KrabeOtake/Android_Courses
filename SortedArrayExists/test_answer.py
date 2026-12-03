#!/usr/bin/env python3
"""Tests for Answer.exists — mirrors the CoderPad C#/Python challenge."""

import unittest

from answer import Answer


class TestAnswerExists(unittest.TestCase):
    def test_examples_from_prompt(self):
        ints = [-9, 14, 37, 102]
        self.assertTrue(Answer.exists(ints, 102))
        self.assertFalse(Answer.exists(ints, 36))

    def test_first_and_last(self):
        ints = [-9, 14, 37, 102]
        self.assertTrue(Answer.exists(ints, -9))
        self.assertTrue(Answer.exists(ints, 14))
        self.assertTrue(Answer.exists(ints, 37))

    def test_empty(self):
        self.assertFalse(Answer.exists([], 1))

    def test_single(self):
        self.assertTrue(Answer.exists([7], 7))
        self.assertFalse(Answer.exists([7], 8))

    def test_duplicates(self):
        ints = [1, 2, 2, 2, 5]
        self.assertTrue(Answer.exists(ints, 2))
        self.assertFalse(Answer.exists(ints, 3))

    def test_large_sorted(self):
        # Up to ~1M items; binary search must stay fast
        ints = list(range(0, 1_000_000))
        self.assertTrue(Answer.exists(ints, 0))
        self.assertTrue(Answer.exists(ints, 999_999))
        self.assertTrue(Answer.exists(ints, 500_000))
        self.assertFalse(Answer.exists(ints, -1))
        self.assertFalse(Answer.exists(ints, 1_000_000))


if __name__ == "__main__":
    unittest.main()
