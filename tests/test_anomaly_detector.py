"""Smoke tests for anomaly_detector."""
import unittest

from chemistry_anomaly import anomaly_detector


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(anomaly_detector, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(anomaly_detector) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
