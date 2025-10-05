import sympy as sp

from var_calc.fixed_ends.symbols import t, x, dx, d2x, d3x, s, v, dv, d2v, d3v
from var_calc.time_dependent.functions import diff_directional
from var_calc.fixed_ends.functions import get_euler_poission_components, get_convex_range
import print_functions

functional = (
        (5 * t - 8.0) * d3x ** 2
        + (35 * t - 5 * t ** 2) * d2x ** 2
        + (9 * t + 1) * dx ** 2
        + (1.7 * t + 4.2) * x ** 2
        + 8 / (1 + t ** 2) * x
)
fi_a = dfi_a = d2fi_a = 0
fi_b = dfi_b = d2fi_b = 0


if __name__ == '__main__':

    print_functions.var_calc.functional(functional)

    euler_poisson_components = get_euler_poission_components(functional)
    _helper_expression = sum(euler_poisson_components.values())
    print_functions.var_calc.by_components(_helper_expression, [d3x, d2x, dx, x], 'Euler-Poisson equation')

    subs_dict = {
        x: x + v * s,
        dx: dx + dv * s,
        d2x: d2x + d2v * s,
        d3x: d3x + d3v * s,
    }

    first_derivative = diff_directional(functional, subs_dict, s)
    second_derivative = diff_directional(first_derivative, subs_dict, s)

    split_symbols = [d3v ** 2, d2v ** 2, dv ** 2, v ** 2]
    print_functions.var_calc.by_components(second_derivative, split_symbols, 'Second derivative')

    convex_range = get_convex_range(euler_poisson_components)
    print_functions.var_calc.convex_range(convex_range)
