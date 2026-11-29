#!/usr/bin/env python3
"""ISBN-10 and ISBN-13 validation and barcode derivation for authors and publishers.

Local-first command line tool. No API keys, no network access, no personal data.
Validates check digits and derives the EAN-13 barcode number from an ISBN.
Results are appended to a local log file for an audit trail.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_LOG = Path.home() / ".isbn_checker.log"


def clean_isbn(raw: str) -> str:
    """Return only digits and a trailing X/x from an ISBN string."""
    kept = [ch for ch in raw.strip().upper() if ch.isdigit() or ch == "X"]
    return "".join(kept)


def validate_isbn10(raw: str) -> dict:
    """Validate an ISBN-10 check digit.

    Check: (10*d1 + 9*d2 + ... + 1*d10) mod 11 == 0. The final digit may be X (= 10).
    """
    isbn = clean_isbn(raw)
    result = {
        "input": raw,
        "type": "ISBN-10",
        "normalized": isbn,
        "valid": False,
        "reason": "",
        "barcode": None,
    }
    if len(isbn) != 10:
        result["reason"] = f"ISBN-10 must have 10 digits (got {len(isbn)})"
        return result
    if "X" in isbn[:-1]:
        result["reason"] = "X is only allowed as the final check digit"
        return result
    try:
        digits = [10 if ch == "X" else int(ch) for ch in isbn]
    except ValueError:
        result["reason"] = "ISBN contains invalid characters"
        return result
    total = sum((10 - i) * d for i, d in enumerate(digits))
    if total % 11 != 0:
        result["reason"] = f"check digit failed (weighted sum {total} is not divisible by 11)"
        return result
    result["valid"] = True
    result["barcode"] = derive_barcode_from_isbn10(isbn)
    return result


def validate_isbn13(raw: str) -> dict:
    """Validate an ISBN-13 check digit.

    Check: (d1 + 3*d2 + d3 + 3*d4 + ... + d13) mod 10 == 0.
    """
    isbn = clean_isbn(raw)
    result = {
        "input": raw,
        "type": "ISBN-13",
        "normalized": isbn,
        "valid": False,
        "reason": "",
        "barcode": None,
    }
    if len(isbn) != 13:
        result["reason"] = f"ISBN-13 must have 13 digits (got {len(isbn)})"
        return result
    if not isbn.isdigit():
        result["reason"] = "ISBN-13 must contain only digits"
        return result
    digits = [int(ch) for ch in isbn]
    total = sum(d if i % 2 == 0 else 3 * d for i, d in enumerate(digits))
    if total % 10 != 0:
        result["reason"] = f"check digit failed (weighted sum {total} is not divisible by 10)"
        return result
    result["valid"] = True
    result["barcode"] = isbn
    return result


def derive_barcode_from_isbn10(isbn10: str) -> str:
    """Derive the EAN-13 barcode number from a valid ISBN-10.

    Prefix with 978, drop the old check digit, compute the ISBN-13 check digit.
    """
    body = "978" + isbn10[:-1]
    total = sum(int(ch) if i % 2 == 0 else 3 * int(ch) for i, ch in enumerate(body))
    check = (10 - (total % 10)) % 10
    return body + str(check)


def detect_type(raw: str) -> str:
    """Heuristically detect ISBN-10 vs ISBN-13 from the cleaned string."""
    isbn = clean_isbn(raw)
    if len(isbn) == 13:
        return "ISBN-13"
    if len(isbn) == 10:
        return "ISBN-10"
    return "unknown"


def validate_isbn(raw: str, prefer: str | None = None) -> dict:
    """Validate an ISBN, auto-detecting type or honoring a preference."""
    isbn = clean_isbn(raw)
    if prefer == "ISBN-10" or (prefer is None and len(isbn) == 10):
        return validate_isbn10(raw)
    if prefer == "ISBN-13" or (prefer is None and len(isbn) == 13):
        return validate_isbn13(raw)
    if prefer is None:
        return {
            "input": raw,
            "type": "unknown",
            "normalized": isbn,
            "valid": False,
            "reason": f"cannot determine ISBN type (cleaned length {len(isbn)}, expected 10 or 13)",
            "barcode": None,
        }
    if prefer == "ISBN-10":
        return validate_isbn10(raw)
    return validate_isbn13(raw)


def log_result(result: dict, log_path: Path = DEFAULT_LOG) -> None:
    """Append a validation result to the local log file."""
    timestamp = datetime.now(timezone.utc).isoformat()
    line = (
        f"{timestamp} | {result['type']} | {result['input']} | "
        f"valid={result['valid']} | barcode={result['barcode']} | {result['reason']}\n"
    )
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(line)


def format_result(result: dict) -> str:
    """Format a validation result for human-friendly terminal output."""
    status = "VALID" if result["valid"] else "INVALID"
    lines = [
        f"ISBN:        {result['input']}",
        f"Type:        {result['type']}",
        f"Normalized:  {result['normalized']}",
        f"Status:      {status}",
    ]
    if result["barcode"]:
        lines.append(f"Barcode:     {result['barcode']}")
    if result["reason"]:
        lines.append(f"Detail:      {result['reason']}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="isbn-check",
        description="Validate ISBN-10 and ISBN-13 check digits and derive the EAN-13 barcode number.",
    )
    parser.add_argument("isbn", nargs="+", help="One or more ISBNs to validate")
    parser.add_argument(
        "--type",
        choices=["ISBN-10", "ISBN-13"],
        default=None,
        help="Force ISBN type instead of auto-detecting",
    )
    parser.add_argument(
        "--log",
        default=str(DEFAULT_LOG),
        help=f"Path to the local results log (default: {DEFAULT_LOG})",
    )
    parser.add_argument(
        "--no-log",
        action="store_true",
        help="Print results without writing to the local log",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    log_path = Path(args.log)
    exit_code = 0
    for raw in args.isbn:
        result = validate_isbn(raw, prefer=args.type)
        print(format_result(result))
        print("-" * 40)
        if not result["valid"]:
            exit_code = 1
        if not args.no_log:
            log_result(result, log_path)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
