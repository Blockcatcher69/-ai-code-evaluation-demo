# Python API Debugging & Evaluation Demo

A portfolio project demonstrating Python API-client debugging, defensive validation, and automated tests.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Tests use mocked HTTP responses and do not contact a live API. See `EVALUATION_REPORT.md` for findings and limitations.
