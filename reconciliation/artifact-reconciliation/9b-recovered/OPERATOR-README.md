# Operator Subsystem (Subsystem 9) — Live Regression Requirement

## Status
This directory implements the **AI Operator / Library Doctor** layer that consumes
authoritative forensic artifacts and emits non-authoritative diagnostics
(DoctorReports), which may later propose actions under governance.

## Mandatory Regression Gate (DO NOT SKIP)

**Unit tests are necessary but NOT sufficient** for Subsystem 9.

Before advancing any Operator changes, you MUST run the live filesystem harness:

```bash
PYTHONPATH=src .venv/bin/python -m aletheia_forensis.dev_movies_test "/run/media/deck/20 TB/movies_test"
