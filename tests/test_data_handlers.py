import unittest
from chemistry_anomaly import data_handlers

class TestDataHandlers(unittest.TestCase):
    def test_DataHandler_add_chemical(self):
        dh = data_handlers.DataHandler()
        dh.add_chemical('H', 'Hydrogen')
        self.assertIn('H', dh.chemicals)
        self.assertEqual(dh.chemicals['H'].name, 'Hydrogen')

    def test_DataHandler_parse_reaction(self):
        dh = data_handlers.DataHandler()
        dh.add_chemical('H2O', 'Water')
        dh.add_chemical('CO2', 'Carbon Dioxide')
        reaction_str = "2 H2O => CO2"
        reaction = dh.parse_reaction(reaction_str)
        self.assertEqual(reaction.reactants, {'H2O': 2})
        self.assertEqual(reaction.products, {'CO2': 1})

    def test_Reaction_init(self):
        r = data_handlers.Reaction(reactants={'H2O': 2}, products={'CO2': 1})
        self.assertEqual(r.reactants, {'H2O': 2})
        self.assertEqual(r.products, {'CO2': 1})

if __name__ == '__main__':
    unittest.main()
