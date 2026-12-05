# MLOps Python Package (`regression_model_template`)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.txt)
[![Derived From](https://img.shields.io/badge/Derived_From-fmind%2Fmlops--python--package-blue.svg)](FORK_NOTICE.md)

Deterministic MLOps reference package (`regression_model_template`) using DVC, MLflow, Hydra, and SHAP, maintained as a live validation target for the Dark Gravity CA/CD factory.

**Status (`checked 2026-12-05`):** `CI tested` · Derived from [`fmind/mlops-python-package`](https://github.com/fmind/mlops-python-package) (see [`FORK_NOTICE.md`](FORK_NOTICE.md)).

## What / Why / Status
- **What:** A domain-neutral Python MLOps template (`regression_model_template`) with reproducible training, evaluation, and packaging workflows.
- **Why:** Serves as a continuously tested Python target for Dark Gravity's 5 durable Hatchet steps after Kafka ingestion (6 stages end to end).
- **Status:** Dependencies are pinned, bumped, and scanned; test suite runs in the `512Mi / 500m` compilation sandbox profile.

## Architecture

```mermaid
flowchart LR
  Data["DVC Data & Hydra Config"] --> Train["Training Pipeline"]
  Train --> MLflow["MLflow Tracking & Registry"]
  Train --> Tests["pytest + Ruff + Bandit"]
```

## Quickstart

**Prerequisites:** Python `>= 3.10`, `uv` or `pip`.

```bash
git clone https://github.com/lgcorzo/mlops-python-package.git
cd mlops-python-package
uv sync --extra dev
uv run pytest -q
```

## Evidence Table

| Claim | Assurance Level | Evidence | Reproduce |
| :--- | :--- | :--- | :--- |
| Unit & pipeline tests pass | `CI tested` | [`tests/`](tests/) | `uv run pytest -q` |
| Fork origin & upstream attribution | `Implemented` | [`FORK_NOTICE.md`](FORK_NOTICE.md) | `cat FORK_NOTICE.md` |

## Limitations & Non-Goals
- **Derived repository:** Core MLOps structure originates from `fmind/mlops-python-package`; see [`docs/upstream-guide.md`](docs/upstream-guide.md) for the full upstream tutorial.
- **No third-party certification:** No external compliance certification is claimed.

## Documentation & Governance
- **Upstream Tutorial:** [`docs/upstream-guide.md`](docs/upstream-guide.md)
- **Diagrams:** [`docs/diagrams/`](docs/diagrams/)
- **Contributing:** [`CONTRIBUTING.md`](CONTRIBUTING.md) · **Security:** [`SECURITY.md`](SECURITY.md) · **Changelog:** [`CHANGELOG.md`](CHANGELOG.md)
- **License:** MIT ([`LICENSE.txt`](LICENSE.txt)) — original authorship belongs to the upstream authors.
