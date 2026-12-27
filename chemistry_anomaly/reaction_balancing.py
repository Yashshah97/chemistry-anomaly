def balance_equation(reactants, products):
    """
    Calculate the balanced chemical equation.

    Args:
        reactants (dict): Dictionary of reactant molecules and their stoichiometry.
        products (dict): Dictionary of product molecules and their stoichiometry.

    Returns:
        dict: Balanced chemical equation with reactants and products.
    """
    # Create a copy of the input dictionaries to avoid modifying them directly
    balanced = {k: v for k, v in reactants.items()}
    balanced.update({k: v for k, v in products.items()})

    # Find the least common multiple (LCM) of all coefficients
    lcm = 1
    for coeff in balanced.values():
        lcm = lcm * coeff // math.gcd(lcm, coeff)

    # Scale each coefficient to the LCM
    for molecule, coeff in balanced.items():
        balanced[molecule] *= lcm // coeff

    return balanced


import math
