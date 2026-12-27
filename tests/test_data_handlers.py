"""Smoke tests for data_handlers."""
import unittest

from chemistry_anomaly import data_handlers


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(data_handlers, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(data_handlers) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
