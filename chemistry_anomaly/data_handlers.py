"""
Module to handle data input and formatting for reaction balancing and stoichiometry.

This module provides classes to parse and validate chemical reactions.
"""

class Reaction:
    """
    Represents a chemical reaction with reactants and products.

    Attributes:
        reactants (dict): Dictionary of reactant chemicals with their coefficients.
        products (dict): Dictionary of product chemicals with their coefficients.
    """

    def __init__(self, reactants=None, products=None):
        """
        Initializes the Reaction object.

        Args:
            reactants (dict, optional): Reactant chemicals and their coefficients. Defaults to None.
            products (dict, optional): Product chemicals and their coefficients. Defaults to None.
        """
        self.reactants = reactants if reactants else {}
        self.products = products if products else {}

    def __str__(self):
        return f"Reaction(reactants={self.reactants}, products={self.products})"

class Chemical:
    """
    Represents a chemical compound.

    Attributes:
        symbol (str): Symbol of the chemical.
        name (str): Name of the chemical.
    """

    def __init__(self, symbol, name):
        """
        Initializes the Chemical object.

        Args:
            symbol (str): Symbol of the chemical.
            name (str): Name of the chemical.
        """
        self.symbol = symbol
        self.name = name

class DataHandler:
    """
    Handles data input and formatting for reaction balancing and stoichiometry.

    Attributes:
        chemicals (dict): Dictionary of known chemicals with their symbols and names.
    """

    def __init__(self):
        """
        Initializes the DataHandler object.
        """
        self.chemicals = {}

    def add_chemical(self, symbol, name):
        """
        Adds a chemical to the dictionary.

        Args:
            symbol (str): Symbol of the chemical.
            name (str): Name of the chemical.
        """
        self.chemicals[symbol] = Chemical(symbol, name)

    def parse_reaction(self, reaction_str):
        """
        Parses a string representation of a chemical reaction.

        Args:
            reaction_str (str): String representation of the reaction.

        Returns:
            Reaction: Parsed Reaction object.
        """
        # Split the reaction into reactants and products
        parts = reaction_str.split('=>')
        if len(parts) != 2:
            raise ValueError("Invalid reaction format")

        reactants, products = parts

        # Parse reactants and products
        reactants = self._parse_molecule(reactants)
        products = self._parse_molecule(products)

        return Reaction(reactants, products)

    def _parse_molecule(self, molecule_str):
        """
        Parses a string representation of a chemical molecule.

        Args:
            molecule_str (str): String representation of the molecule.

        Returns:
            dict: Dictionary of chemicals with their coefficients.
        """
        # Split the molecule into individual chemicals
        parts = molecule_str.split('+')
        molecules = [part.strip() for part in parts]

        result = {}
        for molecule in molecules:
            symbol, coefficient = self._parse_coefficient(molecule)
            if symbol not in result:
                result[symbol] = 0
            result[symbol] += int(coefficient)

        return result

    def _parse_coefficient(self, molecule_str):
        """
        Parses a string representation of a chemical with its coefficient.

        Args:
            molecule_str (str): String representation of the chemical and its coefficient.

        Returns:
            tuple: Tuple containing the symbol of the chemical and its coefficient.
        """
        import re
        match = re.match(r'(\d*)(\w+)', molecule_str)
        if not match:
            raise ValueError("Invalid molecule format")

        coefficient, symbol = match.groups()
        if coefficient == '':
            coefficient = 1
        else:
            coefficient = int(coefficient)

        return symbol, str(coefficient)
