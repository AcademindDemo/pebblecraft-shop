# Pebblecraft Shop

Pebblecraft (`pebblecraftdev.com`) is a small, made-up shop for handmade mugs. This repository holds its
storefront (`web/`), its order API (`api/`), its tests (`tests/`) and its database migrations (`migrations/`),
plus the team's Claude Code setup: `CLAUDE.md`, `.claude/` (rules, settings, hooks, a subagent and a skill),
the `order-lookup` MCP server in `.mcp.json` and the Claude Code GitHub workflows in `.github/workflows/`.

This is a demo for Academind's Claude Certified Developer course. It is written in Python, but the concepts
are the same in any language Anthropic's SDKs serve, and the Claude Code setup works the same in any repository.

## Run it

You need [uv](https://docs.astral.sh/uv/) and `jq` (the formatter hook reads its input with it).

```sh
uv sync
source .venv/bin/activate
pytest
PAYMENTS_API_KEY=test uvicorn api.app:create_app --factory --reload
```

The shop opens on http://localhost:8000. Payments go to a made-up provider, so a real checkout fails at the
charge; the tests use a fake one.

## Claude Code

Start `claude` in this folder with the virtual environment active, so `pytest` and `ruff format` (allowed in
`.claude/settings.json`) and the formatter hook find their commands. The Claude Code GitHub workflows need your
own key as the repository secret `ANTHROPIC_API_KEY`.

## Steps

Each step of the course's build lecture is a tag: `step-1-plan`, `step-2-build`, `step-3-release` and
`step-4-review`; `build-pebblecraft-feature` marks the finished build.
