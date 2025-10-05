import sympy as sp

import var_calc.time_dependent.functions
from var_calc.fixed_ends.symbols import t, x, dx, d2x, d2v, dv, v
from var_calc.fixed_ends.functions import get_jacobi_eq, get_euler_eq, get_extrema, check_legendr_conditions, \
    get_conjugate_points
import print_functions

functional = (
        sp.Rational('0.5') * dx ** 2
        - sp.Rational('4.5') * x ** 2
)
ta, tb = 0, 1 * sp.pi / 6
xa, xb = 0, 4

if __name__ == '__main__':

    print_functions.var_calc.functional(functional)

    euler_eq = get_euler_eq(functional)
    print_functions.var_calc.by_components(euler_eq, [d2x, dx, x], 'Euler equation')

    _, _, jacobi_eq = get_jacobi_eq(functional)
    print_functions.var_calc.by_components(jacobi_eq, [d2v, dv, v], 'Jacobi equation')

    boundary_conditions = {
        x.subs(t, ta): xa,
        x.subs(t, tb): xb,
    }
    extrema_solution = get_extrema(euler_eq, boundary_conditions)
    print_functions.base.separator1()
    print(f'Extrema solution:\nx(t) =\n\t{extrema_solution}')

    boundary_conditions = {
        v.subs(t, ta): xa,
        v.subs(t, tb): xb,
    }
    conjugate_points = get_conjugate_points(jacobi_eq, boundary_conditions)
    print_functions.base.separator1()
    print('Conjugate points:')
    for point in conjugate_points:
        print('\t', point)

    legendr_condition = check_legendr_conditions(functional)
    print_functions.var_calc.legendr_condition(legendr_condition)

    s = sp.Symbol('s')
    subs_dict = {
        x: x + s * v,
        dx: dx + s * dv,
    }

    first_derivative = var_calc.time_dependent.functions.diff_directional(functional, subs_dict, s)
    split_symbols = [dx * dv, dx * v, x * dv, x * v, x, v]
    print_functions.var_calc.by_components(first_derivative, split_symbols, 'First derivative')
