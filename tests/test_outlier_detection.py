"""Smoke tests for outlier_detection."""
import unittest

from chemistry_anomaly import outlier_detection


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(outlier_detection, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(outlier_detection) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
