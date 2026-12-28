# Usage

```python
import chemistry_anomaly
```

Each module is self-contained; see docstrings for the API:

- `chemistry_anomaly.anomaly_detector` — Main entry point for the anomaly detector
- `chemistry_anomaly.data_handlers` — Handles data input and formatting for reaction balancing and stoichiometry
- `chemistry_anomaly.outlier_detection` — Streaming outlier detection algorithm with adaptive thresholds
- `chemistry_anomaly.reaction_balancing` — Calculates the balanced chemical equation based on given reactants and products
- `chemistry_anomaly.stoichiometry` — Handles stoichiometric calculations for reaction balancing
- `chemistry_anomaly.tests` — Unit tests and integration tests for the anomaly detector
