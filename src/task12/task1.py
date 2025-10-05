import sympy as sp

from var_calc.approx.symbols import t, x, dx, d2x, s, v, dv, d2v
from var_calc.time_dependent.functions import diff_directional
from var_calc.fixed_ends.functions import get_euler_eq, get_extrema
from var_calc.approx.functions import define_steps, euler_approx, approx_solution
import print_functions

functional = (
        + sp.Rational('0.5') * dx ** 2
        - 2 * x
)

ta, tb = 1, 6
fi_a = fi_b = 0

if __name__ == '__main__':
    print_functions.var_calc.functional(functional)
    subs_dict = {
        x: x + v * s,
        dx: dx + dv * s,
    }
    first_derivative = diff_directional(functional, subs_dict, s)
    print_functions.var_calc.by_components(first_derivative, [dx * dv, x * v, v], 'First derivative')

    euler_eq = get_euler_eq(functional)
    print_functions.var_calc.by_components(euler_eq, [d2x, dx, x], 'Euler equation')

    boundary_conditions = {
        x.subs(t, ta): fi_a,
        x.subs(t, tb): fi_b,
    }
    extrema_solution = get_extrema(euler_eq, boundary_conditions)
    print_functions.base.separator1()
    print(f'Extrema solution:\nx(t) =\n\t{extrema_solution}')

    Xi = define_steps(3)
    equations = euler_approx(functional, Xi, ta, tb)
    for i, eq in enumerate(equations):
        print_functions.var_calc.by_components(eq, Xi, f'Approx euler #{i}')

    print(100 * '=')
    print('Approx solution:')
    for key, value in approx_solution(equations, Xi[0], Xi[-1], fi_a, fi_b).items():
        print(f'{key} =\n\t{value}')



