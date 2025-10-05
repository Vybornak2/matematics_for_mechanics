from var_calc.fixed_ends.symbols import t, x, dx, d2x, d3x, s, v, dv, d2v
from var_calc.time_dependent.functions import diff_directional
from var_calc.fixed_ends.functions import get_euler_poission_components, get_extrema, get_euler_poisson_eq
import print_functions

if __name__ == '__main__':
    functional = (
            4 * d2x ** 2
            + 56 * x
    )

    ta, tb = -4, 4
    x_a = dx_a = 0
    x_b = dx_b = 0

    print_functions.var_calc.functional(functional)

    euler_poisson_components = get_euler_poission_components(functional)
    _helper_expression = sum(euler_poisson_components.values())
    print_functions.var_calc.by_components(_helper_expression, [d2x, dx, x], 'Euler-Poisson equation')

    subs_dict = {
        x: x + v * s,
        dx: dx + dv * s,
        d2x: d2x + d2v * s,
    }

    first_derivative = diff_directional(functional, subs_dict, s)
    second_derivative = diff_directional(first_derivative, subs_dict, s)

    split_symbols = [d2v ** 2, dv ** 2, v ** 2, v]
    print_functions.var_calc.by_components(second_derivative, split_symbols, 'Second derivative')

    euler_poisson_equation = get_euler_poisson_eq(*euler_poisson_components.values())
    boundary_conditions = {
        x.subs(t, ta): x_a,
        x.subs(t, tb): x_b,
        dx.subs(t, ta): dx_a,
        dx.subs(t, tb): dx_b,
    }
    extrema_solution = get_extrema(euler_poisson_equation, boundary_conditions)
    print_functions.base.separator1()
    print(f'Extrema solution:\nx(t) =\n\t{extrema_solution}')

