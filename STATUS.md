STATUS
======

What was built
--------------
A local-first Python CLI for authors and publishers that validates ISBN-10 and ISBN-13 check digits, derives the EAN-13 barcode number from a valid ISBN-10, and appends results to a local log file. No API keys, no network access, no personal data. MIT licensed, credit to Asdale Dynamics, LLC.

Files
-----
- isbncheck.py      CLI and validation logic (executable via ./isbncheck.py). Functions: validate_isbn10, validate_isbn13, derive_barcode_from_isbn10, validate_isbn, log_result, format_result, main
- test_isbncheck.py 23 unit tests covering check-digit math, barcode derivation, type detection, and input cleaning
- README.md         Usage section with copy-paste commands, example output, test commands, license credit, beginner-friendly tone
- LICENSE           MIT License, Copyright (c) 2026 Asdale Dynamics, LLC (exact line)
- idea.md           Idea quality-gate record (VERDICT: BUILD)
- STATUS.md         This file

How to run
----------
Prerequisites: Python 3 (3.13.5 tested). No dependencies to install.

Validate one or more ISBNs:
    python3 isbncheck.py 978-0-306-40615-7
    python3 isbncheck.py 0-306-40615-2 978-1-23456-789-7 0-306-40615-3

Run directly:
    ./isbncheck.py 978-0-306-40615-7

Force an ISBN type:
    python3 isbncheck.py --type ISBN-10 0306406152

Custom log file:
    python3 isbncheck.py --log ./isbn_validations.log 978-0-306-40615-7

No-log mode (print only):
    python3 isbncheck.py --no-log 978-0-306-40615-7

Default log location: ~/.isbn_checker.log

Exit code: 0 when all ISBNs valid, 1 if any invalid.

Verification results
--------------------
- python3 -m unittest test_isbncheck.py -v : 23 tests, OK
- ./isbncheck.py (shebang/direct execution) : works, exit 1 on invalid input, exit 0 when all valid
- Custom --log path : writes appended results correctly
- X check digit (ISBN-10) : validated correctly (0-8044-2957-X)
- ISBN-10 -> EAN-13 barcode derivation : verified 0306406152 -> 9780306406157, and result re-validates as ISBN-13
- LICENSE copyright line: "Copyright (c) 2026 Asdale Dynamics, LLC" (exact)
- README credits Asdale Dynamics, LLC and includes a Usage section with copy-paste commands using `python3`
- No stubs, TODOs, placeholder content, secrets, API keys, or personal data
- No .github/workflows files
- Example ISBNs in README/idea.md verified factually correct against the check-digit math

Known gaps
----------
- Barcode output is the EAN-13 number only; no rendered barcode image is generated.
- Log file is plain text appended locally; no log rotation or structured format.
- Only Python standard library is used; no external packaging (no setup.py/pyproject.toml) yet.
- Default log lives in the user's home directory (~/.isbn_checker.log), not the project folder.
