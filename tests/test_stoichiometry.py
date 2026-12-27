"""Smoke tests for stoichiometry."""
import unittest

from chemistry_anomaly import stoichiometry


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(stoichiometry, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(stoichiometry) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
