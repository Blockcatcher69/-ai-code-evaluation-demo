# Reproducible Test Cases

## Prerequisites
- Python 3.10 or newer recommended.
- pip.
- Network access is not required for the tests; HTTP is mocked.

## Setup
```bash
git clone https://github.com/Blockcatcher69/-ai-code-evaluation-demo.git
cd -ai-code-evaluation-demo
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
```

## Run
```bash
python -m unittest discover -s tests -v
```

## Cases and expected behavior
1. Valid payload: returns status and load_mw as a float; request includes timeout; HTTP status check runs.
2. HTTP error: raises ApiClientError.
3. Timeout: raises ApiClientError with timeout context.
4. Invalid JSON: raises ApiClientError.
5. JSON array instead of object: raises ApiClientError.
6. Missing status: raises ApiClientError.
7. Negative load: raises ApiClientError.
8. NaN load: raises ApiClientError.
9. Invalid timeout values (zero, negative, infinity, NaN, boolean): raises ValueError.

## Observed evidence currently recorded
`TEST_RESULTS.txt` records **9 tests, PASS (9/9)**. The test suite uses mocked HTTP responses and does not contact a live API. Re-run the command above in the target environment to independently reproduce the result.
