"""Demo for Chemistry Anomaly Detector."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import chemistry_anomaly

print("Chemistry Anomaly Detector", "v" + chemistry_anomaly.__version__)
print("modules:", [m for m in dir(chemistry_anomaly) if not m.startswith('_')])
