# Claude Code guidance

This file gives repository-specific context to Claude Code. It does not imply Anthropic endorsement or affiliation.

## Project

- This is a minimal, vendor-neutral Python cloud-service starter.
- The example exposes only `/health`; it does not call Claude or any external API.
- Runtime code uses the Python standard library and lives in `src/cloud_agent_starter/`.
- Tests use `unittest` and live in `tests/`.

## Working agreements

- Keep changes focused and preserve the small, dependency-free example unless the task calls for a dependency.
- Never add real credentials, tokens, or private user data. Read secrets from the environment or a secret manager.
- Do not claim production readiness, security certification, or vendor affiliation without verifiable evidence.
- Add or update tests when behavior changes.

## Verification

Run from the repository root:

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```
