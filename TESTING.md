# Testing Guide

This project uses `pytest` with `pytest-cov`.

## Setup

Create and activate a virtual environment, then install the package with dev dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
```

## Run The Full Test Suite

```bash
python -m pytest
```

This runs the full suite with:

- strict pytest config
- coverage reporting
- a minimum coverage gate of `90%`

## Run Coverage Explicitly

```bash
python -m pytest --cov=mcp_swagger_ui --cov-report=term-missing
```

## Run A Single Test File

```bash
python -m pytest tests/test_openapi_like.py
```

## Run A Single Test

```bash
python -m pytest tests/test_server.py -k docs_openapi
```

## What Is Covered

The current suite covers:

- public FastAPI docs mounting helpers
- OpenAPI-like schema generation
- FastMCP introspection helpers
- fallback compatibility paths
- custom HTML builder output

## Coverage Standard

Coverage is enforced in [pyproject.toml](./pyproject.toml):

- `--cov-fail-under=90`
- branch coverage enabled

If the suite drops below `90%`, CI or local test execution should fail.
