import sympy as sp

from var_calc.time_dependent.symbols import t, x, dx, d2x
from var_calc.fixed_ends.functions import get_jacobi_eq, get_euler_eq

import print_functions

if __name__ == '__main__':
    functional = (
            (8 * t ** 2 + 5 * t) * dx ** 2
            + (sp.Rational('6.5') * t + sp.Rational('0.7')) * x ** 2
            + (4 * t + 1) * x
    )
    # ta, tb = 0, 1
    xa, xb = 0, 5

    print_functions.var_calc.functional(functional)

    euler_eq = get_euler_eq(functional)
    print_functions.var_calc.by_components(euler_eq, [d2x, dx, x], 'Euler equation')

    P, Q, jacobi_eq = get_jacobi_eq(functional)
    print_functions.base.print_dict('P, Q', {'P': P, 'Q': Q})

    roots = sp.solve(P)
    print_functions.base.print_dict('Roots of P', {'x1': roots[0], 'x2': roots[1]})

