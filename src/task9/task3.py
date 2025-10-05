import sympy as sp

import var_calc
import print_functions

t, x, dx, u, du, v, dv, w, dw, s = sp.symbols('t x dx u du v dv w dw s')

func = ((30 / 20) * x ** 2 + (7 / 20) * x) * du ** 2 - (2 * x ** 2 + 1) * u
interval = (6, 10)

if __name__ == '__main__':
    subs_dict = {
        u: u + v * s,
        du: du + dv * s,
    }
    first_derivative = var_calc.time_dependent.functions.diff_directional(func, subs_dict, s)
    split_symbols = [du * dv, u * v, v]
    print_functions.var_calc.by_components(first_derivative, split_symbols,
                                           'First directional derivative dF(u, v)')

    subs_dict = {
        u: u + w * s,
        du: du + dw * s,
    }
    second_derivative = var_calc.time_dependent.functions.diff_directional(first_derivative, subs_dict, s)
    split_symbols = [dv * dw, v * w, v, w]
    print_functions.var_calc.by_components(second_derivative, split_symbols,
                                           'Second directional derivative d2F(u, v, w)')
