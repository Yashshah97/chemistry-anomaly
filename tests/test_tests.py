import unittest
from chemistry_anomaly import tests

class TestChemistryAnomalyTests(unittest.TestCase):

    def test_is_anomalous(self):
        self.assertTrue(tests.is_anomalous("H2 + O2 -> H2O"))
        self.assertFalse(tests.is_anomalous("2 H2 + O2 -> 2 H2O"))

    def test_count_atoms(self):
        self.assertEqual(tests.count_atoms('H2O'), {'H': 2, 'O': 1})
        self.assertEqual(tests.count_atoms('CO2'), {'C': 1, 'O': 2})

if __name__ == '__main__':
    unittest.main()
