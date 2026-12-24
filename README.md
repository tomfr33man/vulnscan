# VulnScan

An educational TCP port scanner project built with Python, with planned evolution toward basic service identification and initial security checks.

## About the Project

**VulnScan** is my first cybersecurity project, focused on hands-on learning of Python, TCP/IP networking fundamentals, and software engineering best practices.

The goal is to build the tool incrementally, understanding each architectural decision and implementation step, starting with the Python standard library for the core scanner.

## Current Status

**Under development (single and multi-port TCP scanning implemented; `scan_port()` test suite complete).**

The core scanning functions (`scan_port()` and `scan_ports()`) are implemented in `src/vulnscan/scanner.py`. The `pytest` suite is split into unit and local integration tests, covering all execution paths of `scan_port()` (11 passing tests; 81% coverage on `scanner.py` — the 4 remaining uncovered lines belong to `scan_ports()`).

## What Already Exists

- Git repository initialized and connected to GitHub.
- Python virtual environment (`.venv/`) configured with Python 3.15.3.
- `.gitignore` configured for Python, virtual environments, environment variables, and generated reports in `reports/`.
- `requirements.txt` reserved for runtime dependencies (currently empty — the core scanner uses only the Python standard library).
- `requirements-dev.txt` listing development/testing dependencies (`pytest` and `pytest-cov`).
- `pyproject.toml` configuring `pytest` (`pythonpath = ["src"]`, `testpaths = ["tests"]`).
- `src/` layout structure (`src/vulnscan/`, `docs/`, `reports/`, and `tests/`).
- `reports/.gitkeep` to keep the reports directory tracked while empty.
- Initial architecture documentation in [docs/architecture.md](docs/architecture.md).
- `src/vulnscan/scanner.py` implementing:
  - `scan_port(host, port, timeout=1.0)` — checks a single TCP port (`open`, `closed`, `filtered`, or `error`).
  - `scan_ports(host, ports, timeout=1.0)` — scans multiple unique ports in ascending order, returning `{port: status}`.
- `tests/unit/test_scanner.py` with 9 mocked unit tests for `scan_port()` using a reusable `pytest` fixture, `side_effect`, and `@pytest.mark.parametrize` (`open`, `closed`, `filtered`, `error`, and invalid ports).
- `tests/integration/test_scanner_integration.py` with 2 local integration tests against `127.0.0.1` (`open` and `closed` ephemeral TCP ports).

## Planned Features (Not Yet Implemented)

- Unit and local tests for `scan_ports()` (and future hardening for invalid port types such as `float` or `bool`).
- Command-line interface (`cli.py`) with input validation (IP/host, ports, and timeout) integrated into `main.py`.
- Structured terminal output and report export (e.g., JSON/TXT) inside `reports/`.
- Controlled concurrency for faster multi-port scanning.
- Basic service identification via *banner grabbing*.
- Educational security checks for common vulnerabilities and misconfigurations.

## Current Structure

```text
vulnscan/
├── .gitignore
├── pyproject.toml
├── README.md
├── requirements-dev.txt
├── requirements.txt
├── docs/
│   └── architecture.md
├── reports/
│   └── .gitkeep
├── src/
│   └── vulnscan/
│       ├── __init__.py
│       ├── main.py
│       └── scanner.py
└── tests/
    ├── integration/
    │   └── test_scanner_integration.py
    └── unit/
        └── test_scanner.py
```

See [docs/architecture.md](docs/architecture.md) for the planned evolution of the architecture and module responsibilities.

## Running Tests

With the virtual environment activated:

```bash
python -m pip install -r requirements-dev.txt
pytest
```

Run unit or local integration tests separately:

```bash
pytest tests/unit/
pytest tests/integration/
```

To check test coverage:

```bash
pytest --cov=vulnscan --cov-report=term-missing
```

## Technologies

- Python 3.15.3 (standard library for the core scanner)
- pytest & pytest-cov (development/testing)
- Git & GitHub

## Ethical and Legal Disclaimer

This tool is intended **exclusively for educational purposes** and testing against your own environments (such as `localhost` / `127.0.0.1` and controlled labs) or systems with **prior, documented authorization**. Do not scan third-party systems, APIs, or domains without explicit permission.
