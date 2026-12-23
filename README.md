# cloud-agent-starter

A small, vendor-neutral starting point for cloud-hosted agent projects. It includes a runnable Python health-check service, tests, continuous integration, and contributor guidance, including instructions for Claude Code.

This repository is a starter—not an Anthropic product, an official Claude integration, or a production-ready deployment. It intentionally contains no API keys, paid-service dependencies, or claims of affiliation.

## Quick start

Requires Python 3.11 or newer. From the repository root:

```sh
PYTHONPATH=src python -m cloud_agent_starter
```

The service listens on `0.0.0.0` and uses port `8080` by default. Set `PORT` to change it. Check the health endpoint at `http://localhost:8080/health`.

Run the test suite with:

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

## What's included

- A minimal HTTP health endpoint using only the Python standard library.
- Tests for the health response and unknown routes.
- GitHub Actions CI on Python 3.11 and 3.13.
- `CLAUDE.md` with repository-specific guidance for Claude Code.
- Contribution and vulnerability-reporting guidance.

## Starting your project

Fork or use this repository as a starting point, then replace the sample health service with your actual application. Before deploying, add the runtime, authentication, observability, and deployment configuration your project needs. Do not commit credentials; use your hosting provider's secret manager.

See [CONTRIBUTING.md](CONTRIBUTING.md) for local checks and pull request expectations. The project is licensed under the [MIT License](LICENSE).
