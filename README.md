<!-- SIMPLY ENGINEERED / PROJECT 04 -->
<p align="center"><img src="assets/banner.svg" width="100%" alt="Move. With clarity. Clean membership plans before moving collaboration spaces."></p>

# workspace-migration-planner

**Python 3.10+ · DATA VALIDATION · Educational portfolio prototype**

[Simply Engineered](https://github.com/simpedro) · [Source](app.py) · [Tests](test_app.py) · [CI](.github/workflows/tests.yml)

Dry-run migration planning with email syntax validation, membership deduplication and skip reasons. No browser automation, API access or real account data.

<p align="center"><img src="assets/flow.svg" width="100%" alt="Three synthetic rows yield one accepted membership and two skipped rows."></p>

## How it works

| Stage | Implementation |
| --- | --- |
| **01 · Read rows** | Group + email |
| **02 · Validate** | Normalize + dedup |
| **03 · Plan** | Accepted / skipped |

## Architecture

<p align="center"><img src="assets/architecture.svg" width="100%" alt="Read rows → Validate → Plan; In-memory set · normalized membership keys"></p>

## Run the demo

Python 3.10 or later; no third-party dependencies.

```bash
git clone https://github.com/simpedro/workspace-migration-planner.git
cd workspace-migration-planner
python app.py
python -m unittest -v
```

**Expected behavior:** Three synthetic rows yield one accepted membership and two skipped rows.

## Repository structure

- `app.py` — Implementation and sample scenario
- `test_app.py` — Regression tests
- `assets/` — Original animated SVG illustrations
- `.github/workflows/` — Continuous integration

## Scope and privacy

An educational portfolio prototype inspired by common operational automation challenges. All examples are fictional and the implementation is newly written; this is not a production system or a copy of employer-owned software. No corporate data, endpoints, credentials, internal names or production source code are included. Visuals illustrate the local sample; they are not live dashboards.

---

<p align="center"><strong>simpedro.</strong> · Made with curiosity. Built with purpose.<br><sub>SIMPLY ENGINEERED / 04</sub></p>
