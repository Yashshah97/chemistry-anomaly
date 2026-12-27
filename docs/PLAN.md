# Architecture Plan

- `chemistry_anomaly/anomaly_detector.py` — Main entry point for the anomaly detector
- `chemistry_anomaly/data_handlers.py` — Handles data input and formatting for reaction balancing and stoichiometry
- `chemistry_anomaly/outlier_detection.py` — Streaming outlier detection algorithm with adaptive thresholds
- `chemistry_anomaly/reaction_balancing.py` — Calculates the balanced chemical equation based on given reactants and products
- `chemistry_anomaly/stoichiometry.py` — Handles stoichiometric calculations for reaction balancing
- `chemistry_anomaly/tests.py` — Unit tests and integration tests for the anomaly detector
