import sympy as sp

from var_calc.fixed_ends.symbols import x1, dx1, d2x1, x2, dx2, d2x2
from var_calc.fixed_ends.functions import get_euler_eq_multivar, k_matrix
import print_functions

if __name__ == '__main__':
    functional = (
            4 * dx1 ** 2
            + sp.Rational('0.32') * dx1 * dx2
            + sp.Rational('0.3664') * dx2 ** 2
            - 5 * x1 ** 2
            + sp.Rational('0.4') * x1 * x2
            - 1 * x2 ** 2
    )

    print_functions.var_calc.functional(functional)

    euler_eq1, euler_eq2 = get_euler_eq_multivar(functional)
    print_functions.var_calc.by_components(euler_eq1, [d2x1, d2x2, x1, x2], 'Euler equation 1')
    print_functions.var_calc.by_components(euler_eq2, [d2x1, d2x2, x1, x2], 'Euler equation 2')

    k = k_matrix(functional)
    print_functions.var_calc.k_matrix_results(k)


