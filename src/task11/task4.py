import sympy as sp

from var_calc.free_ends.symbols import t, x, dx, d2x, v, dv, d2v
from var_calc.fixed_ends.functions import get_euler_eq, get_jacobi_eq, check_legendr_conditions
from var_calc.free_ends.functions import get_extrema, get_conjugate_points
import print_functions

functional = (
        1 * dx ** 2
        - 36 * x ** 2
        - 12 * dx
)

ta, tb = 0, 1 * sp.pi / 36

if __name__ == '__main__':

    print_functions.var_calc.functional(functional)

    euler_eq = get_euler_eq(functional)
    print_functions.var_calc.by_components(euler_eq, [d2x, dx, x], 'Euler equation')

    _, _, jacobi_eq = get_jacobi_eq(functional)
    print_functions.var_calc.by_components(jacobi_eq, [d2v, dv, v], 'Jacobi equation')

    f_dx = sp.diff(functional, dx)
    extrema_solution = get_extrema(euler_eq, f_dx, ta, tb)
    print_functions.base.separator1()
    print(f'Extrema solution:\nx(t) =\n\t{extrema_solution}')

    conjugate_point = get_conjugate_points(jacobi_eq)
    print_functions.base.separator1()
    print('Conjugate point:\n\t', conjugate_point)

    legendr_condition = check_legendr_conditions(functional)
    print_functions.var_calc.legendr_condition(legendr_condition)

