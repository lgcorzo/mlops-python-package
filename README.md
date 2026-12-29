# MLOps Python Package (`regression_model_template`)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE.txt)
[![Derived From](https://img.shields.io/badge/Derived_From-fmind%2Fmlops--python--package-blue.svg)](FORK_NOTICE.md)
[![Check](https://github.com/lgcorzo/mlops-python-package/actions/workflows/check.yml/badge.svg)](https://github.com/lgcorzo/mlops-python-package/actions/workflows/check.yml)

Reproducible MLOps reference package (`regression_model_template`, v`2.1.1`) using DVC, MLflow, Hydra/OmegaConf, Pandera, and Kafka, maintained as a Python validation target for the [Dark Gravity](https://github.com/lgcorzo/rust_CACD_autonomous_factory) CA/CD factory.

## 1. Problem Solved & Relationship to Dark Gravity

This package provides a domain-neutral Python MLOps template (`src/regression_model_template/`) covering configuration loading, dataset validation, model training/tracking, and event-driven serving (`controller/kafka_app.py`). Within Dark Gravity, it acts as a Wave 1 Python target exercised through Kafka `mission-ingestion` followed by the 5 durable Hatchet steps.

## 2. Original Work vs. Derived Upstream Code

- **Upstream Origin:** Derived from **Médéric HURIER (`Fmind`)**'s MIT-licensed [`fmind/mlops-python-package`](https://github.com/fmind/mlops-python-package). The original copyright notice is preserved in [`LICENSE.txt`](LICENSE.txt); see [`FORK_NOTICE.md`](FORK_NOTICE.md) and [`docs/upstream-guide.md`](docs/upstream-guide.md).
- **Local Modifications (`lgcorzo`):** Renamed package from the upstream `bikes` demo to `regression_model_template`, added PEP 621 metadata in [`pyproject.toml`](pyproject.toml), added Kafka serving controller (`controller/kafka_app.py`), added security/DoS/log-leakage tests under [`tests/controller/`](tests/controller/), and integrated DVC/MLflow workflows.

## 3. Implementation, Testing & Maturity Status

| Component | Status | Evidence |
|---|---|---|
| Core package layout (`src/regression_model_template/`: `core`, `io`, `controller`, etc.; 32 Python files) | `IMPLEMENTED` | [`src/`](src/) |
| Unit, security, and controller test suite (30 `test_*.py` files) | `CI_TESTED` | [`tests/`](tests/), [`check.yml`](.github/workflows/check.yml) |
| Historical DVC + MLflow pipeline definitions | `IMPLEMENTED` | [`dvc.yaml`](dvc.yaml), [`MLproject`](MLproject) |
| Live Kafka + S3/MLflow end-to-end cluster integration | `EXPERIMENTAL` | Depends on external cluster infrastructure not bundled here |
| Third-party compliance/audit certification | `NOT_VERIFIED` | None claimed |

## 4. Architecture

```mermaid
flowchart LR
  Config["OmegaConf / Pydantic"] --> IO["io/ (DVC Datasets & Configs)"]
  IO --> Core["core/ (Models, Metrics, Schemas)"]
  Core --> MLflow["MLflow Tracking"]
  Core --> Controller["controller/kafka_app.py"]
  Core --> Tests["tests/ (pytest, Ruff, Mypy)"]
```

## 5. Installation & Reproducible Verification

**Prerequisites:** Python `>=3.12,<3.13` (per [`pyproject.toml`](pyproject.toml)) and [Poetry](https://python-poetry.org/) (lockfile: [`poetry.lock`](poetry.lock)).

```bash
git clone https://github.com/lgcorzo/mlops-python-package.git
cd mlops-python-package
poetry install
poetry run pytest -q
```

Console script entry point declared in `pyproject.toml`:

```bash
poetry run regression_model_template --help
```

## 6. Known Limitations & Security Advisories (`2026-12-29`)

- **Open upstream-unpatched Dependabot alerts:** As of `2026-12-29`, 10 Dependabot alerts are open, including `2` critical and `2` high alerts for **`orjson`** (`poetry.lock` and `requirements.txt`, `patched: None` upstream). Do **not** suppress these advisories until an upstream patched release exists.
- **Documentation drift from older upstream guide:** [`docs/upstream-guide.md`](docs/upstream-guide.md) preserves historical tutorial notes (including older "0 high-severity alerts" wording from an earlier snapshot); this `README.md` reflects the live `2026-12-29` status.
- **External services:** Running Kafka/MLflow/S3 workflows end to end requires external services; unit tests run without live cluster access.

## 7. Governance & Links

- **License:** MIT ([`LICENSE.txt`](LICENSE.txt)) — original authorship credited to Médéric HURIER (`Fmind`).
- **Fork Notice:** [`FORK_NOTICE.md`](FORK_NOTICE.md) · **Upstream Guide:** [`docs/upstream-guide.md`](docs/upstream-guide.md)
- **Contributing:** [`CONTRIBUTING.md`](CONTRIBUTING.md) · **Security:** [`SECURITY.md`](SECURITY.md) · **Changelog:** [`CHANGELOG.md`](CHANGELOG.md)
