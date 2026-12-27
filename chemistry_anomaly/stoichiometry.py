"""
Module for handling stoichiometric calculations.

This module provides functions to calculate the number of moles and mass of reactants and products in a chemical reaction.
"""

def calculate_moles(reaction):
    """
    Calculate the number of moles of each substance in the reaction.

    Args:
        reaction (dict): A dictionary where keys are substances and values are their coefficients.

    Returns:
        dict: A dictionary where keys are substances and values are their mole amounts.
    """
    mol = {}
    for substance, coeff in reaction.items():
        if substance not in mol:
            mol[substance] = 0
        mol[substance] += coeff
    return {substance: amount / reaction[substance] for substance, amount in mol.items()}


def calculate_mass(moles):
    """
    Calculate the mass of each substance given their mole amounts.

    Args:
        moles (dict): A dictionary where keys are substances and values are their mole amounts.

    Returns:
        dict: A dictionary where keys are substances and values are their masses.
    """
    atomic_weights = {
        'H': 1.00794,
        'C': 12.0107,
        'O': 15.9994
        # Add more elements as needed...
    }
    mass = {}
    for substance, amount in moles.items():
        if substance not in mass:
            mass[substance] = 0
        mass[substance] += amount * atomic_weights.get(substance[0], 0)
    return mass


def balance_reaction(reaction):
    """
    Balance a chemical reaction.

    Args:
        reaction (dict): A dictionary where keys are substances and values are their coefficients.

    Returns:
        dict: A balanced version of the input reaction.
    """
    # Simple implementation, does not handle complex reactions...
    for substance in set(reaction.keys()):
        if substance not in reaction or reaction[substance] == 0:
            reaction[substance] = 1
    return reaction


# Example usage:
if __name__ == "__main__":
    reaction = {'H2': 2, 'O2': 1}
    balanced_reaction = balance_reaction(reaction)
    print("Balanced Reaction:", balanced_reaction)

    moles = calculate_moles(balanced_reaction)
    print("Moles:", moles)

    mass = calculate_mass(moles)
    print("Mass:", mass)
