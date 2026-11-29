"""Tests for ISBN-10 and ISBN-13 check-digit math and barcode derivation."""

from __future__ import annotations

import unittest

from isbncheck import (
    clean_isbn,
    derive_barcode_from_isbn10,
    detect_type,
    validate_isbn,
    validate_isbn10,
    validate_isbn13,
)


class TestValidateISBN10(unittest.TestCase):
    def test_valid_isbn10(self):
        result = validate_isbn10("0-306-40615-2")
        self.assertTrue(result["valid"])
        self.assertEqual(result["reason"], "")

    def test_valid_isbn10_with_x_check_digit(self):
        result = validate_isbn10("0-8044-2957-X")
        self.assertTrue(result["valid"])

    def test_invalid_check_digit(self):
        result = validate_isbn10("0-306-40615-3")
        self.assertFalse(result["valid"])
        self.assertIn("check digit", result["reason"])

    def test_wrong_length(self):
        result = validate_isbn10("12345")
        self.assertFalse(result["valid"])
        self.assertIn("10 digits", result["reason"])

    def test_x_not_last_is_invalid(self):
        result = validate_isbn10("X306406152")
        self.assertFalse(result["valid"])

    def test_normalizes_hyphens(self):
        result = validate_isbn10("0 306 40615 2")
        self.assertTrue(result["valid"])
        self.assertEqual(result["normalized"], "0306406152")


class TestValidateISBN13(unittest.TestCase):
    def test_valid_isbn13(self):
        result = validate_isbn13("978-0-306-40615-7")
        self.assertTrue(result["valid"])
        self.assertEqual(result["reason"], "")

    def test_valid_isbn13_all_digits(self):
        result = validate_isbn13("9781234567890")
        self.assertFalse(result["valid"])

    def test_invalid_check_digit(self):
        result = validate_isbn13("978-0-306-40615-8")
        self.assertFalse(result["valid"])
        self.assertIn("check digit", result["reason"])

    def test_wrong_length(self):
        result = validate_isbn13("978030640615")
        self.assertFalse(result["valid"])
        self.assertIn("13 digits", result["reason"])

    def test_no_x_allowed(self):
        result = validate_isbn13("978030640615X")
        self.assertFalse(result["valid"])

    def test_normalizes_hyphens(self):
        result = validate_isbn13("978 0 306 40615 7")
        self.assertTrue(result["valid"])
        self.assertEqual(result["normalized"], "9780306406157")


class TestDetectType(unittest.TestCase):
    def test_detect_isbn10(self):
        self.assertEqual(detect_type("0-306-40615-2"), "ISBN-10")

    def test_detect_isbn13(self):
        self.assertEqual(detect_type("978-0-306-40615-7"), "ISBN-13")

    def test_detect_unknown(self):
        self.assertEqual(detect_type("12345"), "unknown")


class TestValidateAutoDetect(unittest.TestCase):
    def test_auto_detect_isbn10(self):
        result = validate_isbn("0-306-40615-2")
        self.assertEqual(result["type"], "ISBN-10")
        self.assertTrue(result["valid"])

    def test_auto_detect_isbn13(self):
        result = validate_isbn("978-0-306-40615-7")
        self.assertEqual(result["type"], "ISBN-13")
        self.assertTrue(result["valid"])

    def test_force_type(self):
        result = validate_isbn("0306406152", prefer="ISBN-10")
        self.assertTrue(result["valid"])


class TestBarcodeDerivation(unittest.TestCase):
    def test_derive_barcode_from_isbn10(self):
        barcode = derive_barcode_from_isbn10("0306406152")
        self.assertEqual(barcode, "9780306406157")
        self.assertTrue(validate_isbn13(barcode)["valid"])

    def test_barcode_in_valid_result(self):
        result = validate_isbn10("0-306-40615-2")
        self.assertEqual(result["barcode"], "9780306406157")

    def test_barcode_none_when_invalid(self):
        result = validate_isbn10("0-306-40615-3")
        self.assertIsNone(result["barcode"])


class TestCleanISBN(unittest.TestCase):
    def test_strips_formatting(self):
        self.assertEqual(clean_isbn("978-0-306-40615-7"), "9780306406157")

    def test_keeps_trailing_x(self):
        self.assertEqual(clean_isbn("0-306-40615-x"), "030640615X")


if __name__ == "__main__":
    unittest.main()
