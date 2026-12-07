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


## Portfolio evidence pack

The following supporting evidence is provided under `docs/`:

- [Architecture diagram and design choices](docs/ARCHITECTURE.md)
- [Prototype boundaries and completed vs planned work](docs/PROTOTYPE_BOUNDARIES.md)
- [Illustrative API request/response examples](docs/API_EXAMPLES.md)
- [Test setup, cases, expected behavior, and recorded result](docs/TEST_REPRODUCTION.md)
- [90–120 second screen-recording walkthrough script](docs/WALKTHROUGH_SCRIPT.md)
- [Sanitized source excerpts](docs/SANITIZED_SOURCE_EXCERPTS.md)

**Evidence boundary:** API payloads are labeled illustrative. The test record uses mocked HTTP responses; no live API integration is claimed. The walkthrough file is a recording script, not a captured video.
