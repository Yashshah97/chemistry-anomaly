import unittest
from chemistry_anomaly import stoichiometry

class TestStoichiometry(unittest.TestCase):
    def test_calculate_moles(self):
        reaction = {'H2': 2, 'O2': 1}
        moles = stoichiometry.calculate_moles(reaction)
        self.assertEqual(moles['H2'], 2)
        self.assertEqual(moles['O2'], 1)

    def test_calculate_mass(self):
        moles = {'H2': 2, 'O2': 1}
        mass = stoichiometry.calculate_mass(moles)
        self.assertAlmostEqual(mass['H2'], 4.01588, places=5)
        self.assertAlmostEqual(mass['O2'], 15.9994, places=5)

    def test_balance_reaction(self):
        reaction = {'H2': 0}
        balanced_reaction = stoichiometry.balance_reaction(reaction)
        self.assertEqual(balanced_reaction['H2'], 1)
        self.assertEqual(balanced_reaction['O2'], 0)

if __name__ == "__main__":
    unittest.main()
