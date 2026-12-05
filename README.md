# Institutional Intelligence

Standalone market-intelligence and quantitative-research project under 6868.

## Start here
- [Master context, research library and sustainable roadmap](docs/INSTITUTIONAL_INTELLIGENCE_MASTER_CONTEXT.md)
- [Project rules](RULES.md)
- [Agent instructions](CLAUDE.md)

## Run tests
```bash
python3 -m unittest discover -s tests
```

## Current structure
- `core/`: Evidence contract, no-lookahead guard, lazy engine registry, background jobs.
- `engines/`: analytical engines; currently CVD example.
- `adapters/`: read-only integration adapters; currently path-based dashboard loader requiring `II_DASHBOARD_PATH`.
- `tests/`: standard-library tests.

The master context separates implemented functionality from existing dashboard assets, plans, and unverified research leads. Do not assume a listed tool or provider is already integrated.
