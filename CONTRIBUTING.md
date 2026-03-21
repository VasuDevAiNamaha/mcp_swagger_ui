# Contributing

Thanks for your interest in contributing.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Local checks

```bash
python -m pytest
python -m compileall src examples
```

## Pull requests

- Keep changes focused and small.
- Include docs updates for user-facing behavior changes.
- Add or update examples when adding features.
- Prefer Conventional Commit style PR titles or commit messages when possible:
  - `feat: ...`
  - `fix: ...`
  - `docs: ...`
  - `test: ...`
  - `chore: ...`
- Do not manually bump the package version for normal feature work. Releases are prepared through automation.
- See [RELEASING.md](./RELEASING.md) for the maintainer release flow.
