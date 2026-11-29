# ISBN Checker CLI

A small, local-first Python command line tool for authors and publishers that validates ISBN-10 and ISBN-13 check digits, derives the EAN-13 barcode number, and logs results locally. No API keys, no network access, no personal data.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026) — beginner-friendly AI education, books, and practical tools for authors and small businesses.

## Problem it solves

Self-published authors and indie publishers mistype ISBNs when listing books on KDP, Amazon, eBay, or sending files to printers. One wrong digit invalidates the barcode and breaks listings, causing lost sales and rework. This tool lets you check an ISBN offline before you publish, so you catch typos early.

## Usage

Install nothing beyond Python 3. Run from the project folder:

```bash
python isbncheck.py 978-0-306-40615-7
```

Validate several ISBNs at once:

```bash
python isbncheck.py 0-306-40615-2 978-1-23456-789-0 0-306-40615-3
```

Force an ISBN type instead of auto-detecting:

```bash
python isbncheck.py --type ISBN-10 0306406152
```

Write results to a custom log file:

```bash
python isbncheck.py --log ./isbn_validations.log 978-0-306-40615-7
```

Print results without writing to the local log:

```bash
python isbncheck.py --no-log 978-0-306-40615-7
```

By default, results are appended to `~/.isbn_checker.log` so you have an audit trail of every ISBN you validated.

## Example output

```
ISBN:        978-0-306-40615-7
Type:        ISBN-13
Normalized:  9780306406157
Status:      VALID
Barcode:     9780306406157
Detail:      
----------------------------------------
ISBN:        0-306-40615-3
Type:        ISBN-10
Normalized:  0306406153
Status:      INVALID
Barcode:     None
Detail:      check digit failed (weighted sum 133 is not divisible by 11)
----------------------------------------
```

Exit code is 0 when all ISBNs are valid, 1 if any are invalid — convenient for scripts and CI.

## Tests

Run the test suite offline with Python's standard library (no dependencies):

```bash
python -m unittest test_isbncheck.py -v
```

Or with pytest if installed:

```bash
python -m pytest test_isbncheck.py -v
```

## Project structure

- `isbncheck.py` — CLI and validation logic
- `test_isbncheck.py` — tests for check-digit math and barcode derivation
- `LICENSE` — MIT License
- `README.md` — this file
- `STATUS.md` — build and verification notes

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. Credit Asdale Dynamics, LLC in any derivative works per the license terms.
