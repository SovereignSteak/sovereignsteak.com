"""Small arithmetic illustration for the MAX-k-CUT report. Run with python3 demo.py.

Assume the two ratios come from valid constructions and the stated seven-color
lower bound holds. The full proof package checks their certificates and the
two integer exclusions. This script only compares the formulas and lists the
pairs that require those exclusions.
"""

from fractions import Fraction
from math import ceil


def gamma(k):
    extra = k - 3
    return 29 + 18 * extra + 3 * (extra * (extra - 1) // 2)


def weight(k):
    return 57 * k**2 + 741 * k - 720


def main():
    # Both expressions are quadratic. Three evaluations determine the
    # coefficients exactly, with s = k - 10.
    values = [2 * (57 * gamma(k) - weight(k)) for k in (10, 11, 12)]
    constant, first, second = values
    quadratic = Fraction(second - 2 * first + constant, 2)
    linear = first - constant - quadratic
    if (constant, linear, quadratic) != (72, 513, 57):
        raise ArithmeticError("Unexpected crossover polynomial")
    print("For s = k - 10, 2(57 Gamma - W) = 72 + 513s + 57s^2.")
    print("All coefficients are positive, so 1 - 114/W < 1 - 2/Gamma for k >= 10.")

    original = 1 - Fraction(2, gamma(10))
    new = 1 - Fraction(114, weight(10))
    gap = original - new
    if gap != Fraction(6, 225085):
        raise ArithmeticError("Unexpected ten-color gap")
    print(f"At k = 10 the improvement is {original} - {new} = {gap}.")

    # Actual D is the sum of the three canonical minima in integer units.
    # For each D, require lower * D <= B and 119 * B < 117 * D.
    lower = Fraction(41919304391878913878515, 42641068998057436946492)
    candidates = []
    for d in range(1, 296):
        minimum = ceil(lower * d)
        maximum = (117 * d - 1) // 119
        candidates.extend((d, b) for b in range(minimum, maximum + 1))
    if candidates != [(178, 175), (237, 233)]:
        raise ArithmeticError("Unexpected seven-color candidates")
    print("At k = 7 the lower bound alone leaves these (D, B) pairs through D = 295.")
    print(candidates)
    print("Separate certificates exclude both pairs. This illustration stops before that step.")


if __name__ == "__main__":
    main()
