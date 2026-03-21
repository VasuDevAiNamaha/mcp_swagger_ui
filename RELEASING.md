# Releasing

This repository uses an automated release flow designed for open-source Python packages.

## Release Flow

1. Contributors open normal pull requests against `master`.
2. CI runs tests and coverage checks on every pull request.
3. After changes merge to `master`, Release Please evaluates the commit history.
4. Release Please opens or updates a release PR that contains:
   - the next version bump
   - changelog updates
5. When the release PR is merged, Release Please creates:
   - the git tag
   - the GitHub Release
6. The PyPI publish workflow runs from the published GitHub Release.

## What Maintainers Need To Do

For normal releases:

- review and merge the Release Please PR
- confirm the GitHub Release is created
- confirm the PyPI publish workflow succeeds

There should be no need to manually create tags for normal releases.

## Required Repository Setup

Before automated publishing will work, configure:

1. PyPI Trusted Publishing for this repository
2. the `pypi` GitHub Actions environment if you want approval gates or environment protection

## Commit And PR Naming Guidance

Release Please works best when changes use Conventional Commit style prefixes:

- `feat:` for user-visible features
- `fix:` for bug fixes
- `docs:` for documentation changes
- `test:` for test-only changes
- `chore:` for maintenance work

Examples:

- `feat: add prompt argument docs`
- `fix: preserve required tool arguments in generated schema`
- `docs: clarify release workflow`

## Manual Fallback

If release automation is unavailable, maintainers can still release manually by:

1. bumping the version in `pyproject.toml`
2. updating `CHANGELOG.md`
3. tagging the release
4. creating a GitHub Release

The existing publish workflow will still publish from the GitHub Release event.
