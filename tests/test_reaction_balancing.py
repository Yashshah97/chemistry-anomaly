"""Smoke tests for reaction_balancing."""
import unittest

from chemistry_anomaly import reaction_balancing


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(reaction_balancing, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(reaction_balancing) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
