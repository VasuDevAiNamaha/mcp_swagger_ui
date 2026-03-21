# Releasing

This repository uses a maintainer-controlled release flow designed to keep version bumps and PyPI publishing explicit.

## Release Flow

1. Contributors open normal pull requests against `master`.
2. CI runs tests and coverage checks on every pull request.
3. When it is time to release, the maintainer creates a branch named `release/<version>` or `release-<version>`.
4. That release branch updates:
   - `pyproject.toml`
   - `CHANGELOG.md`
5. A release PR is opened from the release branch into `master`.
6. The `Release Guard` workflow checks that:
   - the branch name matches the release pattern
   - the PR author is `VasuDevAiNamaha`
   - `pyproject.toml` and `CHANGELOG.md` are updated
   - the changelog contains the same version as `pyproject.toml`
7. After the release PR is merged to `master`, the maintainer pushes a matching tag such as `v0.1.2`.
8. The PyPI publish workflow runs only for pushed `v*` tags and only if:
   - the tag commit is on `master`
   - the tag matches the package version in `pyproject.toml`

## What Maintainers Need To Do

For normal releases:

1. create a branch such as `release/0.1.2`
2. update `pyproject.toml` to the release version
3. add the matching release notes to `CHANGELOG.md`
4. open a PR into `master`
5. merge the PR after CI and `Release Guard` pass
6. pull the updated `master`
7. create and push the matching tag:

```bash
git checkout master
git pull origin master
git tag v0.1.2
git push origin v0.1.2
```

8. approve the `pypi` environment deployment if your environment protection requires approval

## Required Repository Setup

Before automated publishing will work, configure:

1. PyPI Trusted Publishing for this repository
2. the `pypi` GitHub Actions environment if you want approval gates or environment protection

## Manual Fallback

If release automation is unavailable, maintainers can still release manually by:

1. bumping the version in `pyproject.toml`
2. updating `CHANGELOG.md`
3. tagging the release
4. pushing the matching `v*` tag from `master`

The existing publish workflow will still publish from the tag event if the tag and package version match.
