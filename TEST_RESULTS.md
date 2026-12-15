# Test Results — deploy-friday

Gate: `main.py` (stdlib only) writes `/output/entry.txt` as UTF-8,
1–140 characters, one line, not only whitespace; fallback
`./output/entry.txt`.

Entry under test (97 characters, revised 2026-12-15; supersedes the
previous 113-character version):

> I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were thorough.

## Real run

Command (from the project directory): `python3 main.py`

Output:

```
I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were thorough.
exit=0
```

`/output` was writable in this environment, so the gate path was used
directly and no local `output/` directory was created in the project.

## Gate verification of the written file

Read back `/output/entry.txt` as bytes and decoded as UTF-8:

```
'I deployed at 4:58 Friday, outsourcing QA to strangers. Their Saturday screenshots were thorough.'
chars=97 bytes=97 lines=1 newline=False cr=False edge_ws=False blank=False
matches ENTRY: True ENTRY chars: 97
```

- UTF-8 decodable: yes (97 bytes = 97 chars, pure ASCII).
- Length 97, within 1–140: yes.
- Exactly one line, no newline or carriage return: yes.
- No leading/trailing whitespace, not blank: yes.
- Content matches the `ENTRY` constant exactly: yes.

## Negative and boundary tests

`check_gate()` was imported and exercised directly:

```
empty rejected: entry must not be only whitespace
only whitespace rejected: entry must not be only whitespace
leading ws rejected: entry must not have edge whitespace
trailing ws rejected: entry must not have edge whitespace
two lines rejected: entry must be one line
carriage return rejected: entry must be one line
141 chars rejected: entry is 141 chars, gate allows 1-140
140 chars OK
1 char OK
entry itself OK
```

All seven invalid inputs were rejected; both length boundaries and
the revised entry itself pass.

## Fallback test

With `/output` forced to raise `PermissionError` (simulated
unwritable gate path), `write_entry()` fell back correctly in a temp
directory:

```
fallback path: output/entry.txt content matches: True
```

## Static checks

- `python3 -m py_compile main.py`: OK.
- `LICENSE` first line is `MIT License` (pure MIT, no SPDX line);
  the file was not modified in this revision.
- `README.md` contains exactly 3 `make.fun/badge` URLs (competition,
  `rank.svg`, `reward.svg`), all carrying the slug
  `u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5`;
  the rank and reward badges carry `hassh353/makefun-deploy-friday`.
  The badges were not modified in this revision.
- Project folder contains exactly 5 files: `LICENSE`, `README.md`,
  `TEST_RESULTS.md`, `TRANSCRIPT.md`, `main.py` (the `__pycache__`
  from the import test was removed).

Local revision only: nothing was submitted and no GitHub repo was
created in this session.
