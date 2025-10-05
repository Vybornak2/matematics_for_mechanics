from var_calc.sg_dependent.symbols import x, dx_sg1, dx_sg2, d2x_sg1, d2x_sg2, d2x_sg1_sg2, s, v, dv_sg1, dv_sg2
from var_calc.sg_dependent.functions import get_euler_ostrograd_eq
from var_calc.time_dependent.functions import diff_directional
import print_functions

if __name__ == '__main__':
    functional = (
            5 * dx_sg1 ** 2
            + 6 * dx_sg2 ** 2
            + 0.8 * dx_sg1 * dx_sg2
            + 1.0 * x
    )

    ta, tb = -1, 1
    x_a = dx_a = 0
    x_b = dx_b = 0

    print_functions.var_calc.functional(functional)

    euler_ostrograd_eq = get_euler_ostrograd_eq(functional)
    split_symbols = [d2x_sg1, d2x_sg2, d2x_sg1_sg2]
    print_functions.var_calc.by_components(euler_ostrograd_eq, split_symbols, 'Euler-Ostrograd equation')

    subs_dict = {
        x: x + v * s,
        dx_sg1: dx_sg1 + dv_sg1 * s,
        dx_sg2: dx_sg2 + dv_sg2 * s,
    }
    first_derivative = diff_directional(functional, subs_dict, s)
    second_derivative = diff_directional(first_derivative, subs_dict, s)
    split_symbols1 = [dx_sg1 * dv_sg1, dx_sg2 * dv_sg2, dx_sg1 * dv_sg2, dx_sg2 * dv_sg1, v]
    print_functions.var_calc.by_components(first_derivative, split_symbols1, 'First derivative')
    split_symbols2 = [dv_sg1 ** 2, dv_sg2 ** 2, dv_sg1 * dv_sg2, v ** 2]
    print_functions.var_calc.by_components(second_derivative, split_symbols2, 'Second derivative')

