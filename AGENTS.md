# AGENTS.md — instructions for AI coding agents

## Scope
Personal website of Kamshat Baktygerey (KBTU, Information Systems, 3rd year). Static site, five pages + 404, three languages (kk, ru, en), hosted on InfinityFree. Do **not** add a backend, database, login, analytics, cookies, external fonts or third-party scripts.

## Golden rules
1. **Never invent facts** about Kamshat (achievements, roles, grades, club activities, dates). If information is missing, ask; do not fill it in.
2. **Never publish** phone number, home address, IIN, grades, documents or photos of other people.
3. All visible text lives in `tools/content.py` with keys for **kk, ru and en**. Never hard-code text only in HTML or only in one language.
4. Do not edit generated files by hand: change `tools/content.py` or `tools/build.py`, then run `python tools/build.py`.
5. Keep files UTF-8. Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) must display correctly.
6. Images: own work only, ≤ 150 KB, EXIF removed, alt text in three languages.

## Commands
- Build: `python tools/build.py`
- Preview: `python -m http.server 8000`
- Test: `python tests/run_tests.py` (all 21 tests must pass before a commit)

## Conventions
- Semantic HTML, one `h1` per page, `aria-current` on the active nav link, `aria-pressed` on the active language button.
- CSS: variables in `:root`, mobile breakpoints 900 / 760 / 420 px, respect `prefers-reduced-motion`.
- JavaScript: no frameworks, `'use strict'`, wrap `localStorage` in try/catch, fail gracefully (English fallback stays).
- Commit messages: imperative, explain *why* (e.g. "Keep language when following menu links").

## Acceptance criteria
See `docs/requirements.md` (AC-01 … AC-09) and the traceability table in `docs/testing.md`. A change is done only when the related tests pass and the text exists in all three languages.
