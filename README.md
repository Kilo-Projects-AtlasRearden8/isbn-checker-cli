# ISBN Checker CLI

A small, local-first Python command line tool for authors and publishers that validates ISBN-10 and ISBN-13 check digits, derives the EAN-13 barcode number, and logs results locally. No API keys, no network access, no personal data.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026) — beginner-friendly AI education, books, and practical tools for authors and small businesses.

## What it does

An ISBN (International Standard Book Number) ends with a check digit that catches typos. If even one digit is mistyped, the barcode is invalid and your book listing on KDP, Amazon, eBay, or IngramSpark can break — costing sales and forcing rework.

This tool checks an ISBN before you publish so you catch mistakes early, offline, and keeps a local log of every ISBN you validate as an audit trail.

- Validates ISBN-10 check digits (the last digit can be `X`)
- Validates ISBN-13 check digits
- Derives the EAN-13 barcode number from a valid ISBN-10
- Appends each result to a local log file (`~/.isbn_checker.log` by default)
- Returns exit code 0 when all ISBNs are valid, 1 if any are invalid (handy for scripts)

## Who it's for

Self-published authors, indie publishers, and small presses (like Asdale Dynamics, LLC) preparing books for KDP, Amazon, eBay, and IngramSpark. If you list books and type ISBNs by hand, this is for you.

## Usage

Install nothing beyond Python 3. Run from the project folder:

```bash
python3 isbncheck.py 978-0-306-40615-7
```

Validate several ISBNs at once:

```bash
python3 isbncheck.py 0-306-40615-2 978-1-23456-789-7 0-306-40615-3
```

Force an ISBN type instead of auto-detecting:

```bash
python3 isbncheck.py --type ISBN-10 0306406152
```

Write results to a custom log file:

```bash
python3 isbncheck.py --log ./isbn_validations.log 978-0-306-40615-7
```

Print results without writing to the local log:

```bash
python3 isbncheck.py --no-log 978-0-306-40615-7
```

You can also run the file directly:

```bash
./isbncheck.py 978-0-306-40615-7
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
ISBN:        0-306-40615-2
Type:        ISBN-10
Normalized:  0306406152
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

Run the test suite offline with Python's standard library (no dependencies to install):

```bash
python3 -m unittest test_isbncheck.py -v
```

Or with pytest if you have it installed:

```bash
python3 -m pytest test_isbncheck.py -v
```

There are 23 tests covering ISBN-10 and ISBN-13 check-digit math, barcode derivation, type detection, and input cleaning.

## Project structure

- `isbncheck.py` — CLI and validation logic (executable with `./isbncheck.py`)
- `test_isbncheck.py` — tests for check-digit math and barcode derivation
- `README.md` — this file
- `LICENSE` — MIT License
- `idea.md` — idea quality-gate record (VERDICT: BUILD)
- `STATUS.md` — build and verification notes

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. Credit Asdale Dynamics, LLC in any derivative works per the license terms.
