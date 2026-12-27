import unittest
from io import StringIO
import sys

class TestChemistryAnomaly(unittest.TestCase):

    def test_simple_reaction(self):
        # A simple reaction with no anomalies
        reaction = "2 H2 + O2 -> 2 H2O"
        self.assertFalse(is_anomalous(reaction))

    def test_unbalanced_reaction(self):
        # An unbalanced reaction, which is anomalous
        reaction = "H2 + O2 -> H2O"
        self.assertTrue(is_anomalous(reaction))

    def test_invalid_formula(self):
        # A reaction with an invalid formula (e.g., too many atoms of one element)
        reaction = "H4 + O2 -> H2O"
        self.assertTrue(is_anomalous(reaction))

def is_anomalous(reaction):
    """Check if a reaction is anomalous.

    Args:
        reaction: A string representing the chemical reaction in the format
            'reactants -> products'.

    Returns:
        True if the reaction is anomalous, False otherwise.
    """
    # Split the reaction into reactants and products
    reactants, _ = reaction.split(' -> ')
    # Check for unbalanced reactions
    reactant_atoms = count_atoms(reactants)
    product_atoms = count_atoms(reaction.split(' -> ')[1])
    if reactant_atoms != product_atoms:
        return True
    # Check for invalid formulas (e.g., too many atoms of one element)
    for atom, count in reactant_atoms.items():
        if count > 2:  # arbitrary threshold, adjust as needed
            return True
    return False

def count_atoms(formula):
    """Count the number of each type of atom in a chemical formula.

    Args:
        formula: A string representing the chemical formula (e.g., 'H2O').

    Returns:
        A dictionary mapping each element to its count.
    """
    atoms = {}
    for char in formula:
        if char.isalpha():
            element = char
            if element not in atoms:
                atoms[element] = 0
            atoms[element] += int(formula[formula.index(char) + 1:])

    return atoms

if __name__ == '__main__':
    unittest.main()
