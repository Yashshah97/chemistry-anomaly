# Chemistry Anomaly Detector

This project is designed to identify unusual patterns in chemical reactions, helping chemists and researchers detect anomalies that may indicate errors or inconsistencies in reaction balancing and stoichiometry calculations. By leveraging a streaming outlier detection algorithm with adaptive thresholds, this tool provides real-time alerts for potentially problematic reactions. With its pure Python implementation, comprehensive testing, and detailed documentation, users can quickly integrate the Chemistry Anomaly Detector into their workflows.

## What makes it unique

Combines reaction balancing and stoichiometry with a streaming outlier detector with adaptive thresholds — a niche where few ready-made tools exist.

## Features

- **`chemistry_anomaly/anomaly_detector.py`** — Main entry point for the anomaly detector
- **`chemistry_anomaly/data_handlers.py`** — Handles data input and formatting for reaction balancing and stoichiometry
- **`chemistry_anomaly/outlier_detection.py`** — Streaming outlier detection algorithm with adaptive thresholds
- **`chemistry_anomaly/reaction_balancing.py`** — Calculates the balanced chemical equation based on given reactants and products
- **`chemistry_anomaly/stoichiometry.py`** — Handles stoichiometric calculations for reaction balancing
- **`chemistry_anomaly/tests.py`** — Unit tests and integration tests for the anomaly detector

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/chemistry-anomaly.git
cd chemistry-anomaly

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
chemistry-anomaly/
├── chemistry_anomaly/
│   ├── anomaly_detector.py
│   ├── data_handlers.py
│   ├── outlier_detection.py
│   ├── reaction_balancing.py
│   ├── stoichiometry.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **chemistry** · Archetype: **anomaly** ·
Built autonomously by JARVIS on 2026-12-27. MIT licensed.
