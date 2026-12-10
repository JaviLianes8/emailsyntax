# emailsyntax 1.0.0 certification report

Reviewed revision: `ca0817bca9564f11b43ad4ad0d7d8df4bae9711f`. Neither release archive contains this report.

## Final scorecard

| Item | Result | Evidence |
| --- | --- | --- |
| 1 | PASS | Ten exports and six callable signatures compared with public 0.2.0. The changelog records six intentional compatibility differences. |
| 2 | PASS | All ten public names resolve from `emailsyntax`; public examples import from the package. |
| 3 | PASS | Five README and guide example blocks and 12 doctests ran against the candidate and unchanged contracts. |
| 4 | PASS | Strict mypy passed and the wheel ships `py.typed`. An external strict consumer passed after an independent sdist installation. |
| 5 | PASS | Typed failures, bounded messages, and fixed diagnostics for unavailable input or genuine output errors. No traceback in the tested failure modes. |
| 6 | PASS | Contracts cover result fields, octet limits, quoted forms, Unicode opt-in, address literals and both launchers. |
| 7 | PASS | Five pinned primary references, 120 ordinary local CPython comparisons and 120 invalid separators; separate boundary, quoted, international and literal examples. No mailbox existence, DNS/MX, SMTP or delivery validation was performed; this is not full RFC 5322, SMTPUTF8 or IDNA2008 conformance. |
| 8 | PASS | From separate Windows 3.14.2 venvs, independent clean wheel installation and in-place upgrade from the PyPI 0.2.0 wheel. Both launchers, installed imports and pip check passed. |
| 9 | PASS | Real closed-reader, full-output and unavailable-input tests. Both Windows and Ubuntu also verified that caller-owned streams, errors and descriptors were untouched. |
| 10 | PASS | Eight native Windows interpreters and Ubuntu 3.14.4 ran against the exact installed release after upgrading from public 0.2.0. |
| 11 | PASS | Both native archives passed strict Twine. README and GUIDE describe syntax-only scope and the command-line contract. |
| 12 | PASS | The 1.0.0 changelog is dated 2026-12-10 and records compatibility and CLI changes. |
| 13 | PASS | Version 1.0.0, Production/Stable, Python 3.10 through 3.14, MIT metadata and no runtime dependencies. |
| 14 | PASS | All 14 wheel entries and 32 sdist files inspected. RECORD, license, typing marker and console entry point verified. Packaged Git files match by bytes. |
| 15 | PASS | Ruff format and lint, strict mypy and pytest passed on the reviewed release. |
| 16 | PASS | Independent reviewer verified the exact tree, both distributions, all nine interpreter records, the differential upgrade, both launchers and both mutation rounds. |
| 17 | Ready | Release branch derives from main. The merge and registry verification are recorded separately. |
| 18 | PASS | Twelve isolated author mutations were detected. The independent pass detected all 18 mutations after adding the four unavailable-output regressions. |
| 19 | PASS | Five distinct independent reviews converged on the final candidate. |

## Interpreter results

| CPython | Passed | Skipped |
| --- | ---: | ---: |
| Windows 3.10.19 | 446 | 10 |
| Windows 3.11.9 | 446 | 10 |
| Windows 3.11.11 (Blender) | 446 | 10 |
| Windows 3.12.12 | 446 | 10 |
| Windows 3.13.2 | 446 | 10 |
| Windows 3.13.17 | 446 | 10 |
| Windows 3.14.2 | 446 | 10 |
| Windows 3.14.2t (free-threaded build) | 446 | 10 |
| Ubuntu 3.14.4 (WSL) | 456 | 0 |

The ten Windows skips are POSIX-only: eight cases for a full output device and two with the standard-input descriptor closed. Ubuntu ran all ten. The suite ran outside the source tree against the installed package.

## Distribution and upgrade

The baseline wheel from public PyPI (0.2.0) had SHA-256 `8b37d73880b96f9987353066d61a593dfb3b87cb973c8ea586c7ba1c683c67c7`. The audited 1.0.0 wheel had SHA-256 `ccdc56e311d6af18b73078ae001ccc1c7e0e1b15a23dfb93084828828a49f9b7`; the sdist SHA-256 was `2b920069fe894b9d9e86ad837abf4eb18852b699ff00dee38d87740fdb31745e`.

## Independent reviews

- A, Public API and docs: 17 focused Windows tests, including all four unavailable-output modes; API and documentation unchanged by the final test addition.
- B, References: five primary-source pins, 240 synthetic address and separator cases, and six output controls.
- C, CLI and portability: unavailable output in four modes, caller-owned streams preserved, and all ten real Ubuntu full-output and closed-input cases return one diagnostic without a traceback.
- D, Distribution: verified every archive entry, a distinct fresh environment, an actual upgrade from 0.2.0 and both launchers.
- E, Mutation: 93 passing baseline tests and 18 distinct mutations detected by named tests. The original bytes were restored after every trial.
