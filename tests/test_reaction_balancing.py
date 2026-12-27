import unittest
from chemistry_anomaly import reaction_balancing

class TestReactionBalancing(unittest.TestCase):
    def test_balance_equation(self):
        reactants = {'H2': 1, 'O2': 1}
        products = {'H2O': 2}
        expected = {'H2': 2, 'O2': 1, 'H2O': 2}
        self.assertEqual(reaction_balancing.balance_equation(reactants, products), expected)

    def test_balance_equation_zero_coefficients(self):
        reactants = {'H2': 0, 'O2': 1}
        products = {'H2O': 2}
        expected = {'H2': 0, 'O2': 1, 'H2O': 2}
        self.assertEqual(reaction_balancing.balance_equation(reactants, products), expected)

    def test_balance_equation_no_coefficients(self):
        reactants = {}
        products = {'H2O': 2}
        expected = {'H2O': 2}
        self.assertEqual(reaction_balancing.balance_equation(reactants, products), expected)

if __name__ == '__main__':
    unittest.main()
