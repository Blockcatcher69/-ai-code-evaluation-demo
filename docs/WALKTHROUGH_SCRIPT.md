# Short Screen-Recorded Walkthrough (90–120 seconds)

**This is a recording script, not a recording file.** Record the actual desktop session after running the steps below; do not present a scripted result as a captured recording.

## Capture sequence
1. Show the public repository page and point out the README and project purpose (10 seconds).
2. Open `starter_buggy.py`. Explain the missing timeout, HTTP status check, and payload validation (15 seconds).
3. Open `api_client.py`. Show the timeout validation, exception normalization, and schema/value checks (25 seconds).
4. Open `tests/test_api_client.py`. Explain that the network call is mocked so tests are repeatable and offline (15 seconds).
5. In a terminal, run `python -m unittest discover -s tests -v`. Keep the actual terminal output visible; the committed test record reports 9/9 passing (20 seconds).
6. Open `EVALUATION_REPORT.md` and `docs/PROTOTYPE_BOUNDARIES.md`. Explain what is demonstrated and what is explicitly not implemented (15 seconds).

## Suggested narration
"This repository is a compact code-evaluation exercise. I start with intentionally flawed code, identify reliability and validation defects, implement a safer client, and verify the behavior with mocked unit tests. The tests demonstrate the listed cases only; they do not claim a live service integration or production deployment."

## Recording checklist
- Capture the repository URL and the actual terminal run.
- Keep private credentials, tokens, personal files, and unrelated browser tabs off screen.
- Do not expose real API keys or private endpoint URLs.
- Upload the finished recording to a public or shareable location only after reviewing it for secrets.
