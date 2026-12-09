---
description: Releases pebblecraft-shop by running the tests, bumping the version, writing the changelog entry, then tagging and pushing. Use when the user asks to release or ship a new version.
disable-model-invocation: true
argument-hint: [patch|minor]
---

## Steps

1. Run `pytest`. If anything fails, stop and report the failure.
2. Run `bash .claude/skills/release/scripts/commits-since-tag.sh` and write a CHANGELOG.md entry from its output.
3. Run `uv version --bump $ARGUMENTS`, then commit `pyproject.toml`, `uv.lock` and `CHANGELOG.md` as "Release v<version>" and tag that commit with `git tag -a v<version> -m "v<version>"`.
4. Push the commit and the tag with `git push --follow-tags`.
