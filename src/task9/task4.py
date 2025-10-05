import sympy as sp

import var_calc
import print_functions

t, x, dx, u, du, v, dv, w, dw, s = sp.symbols('t x dx u du v dv w dw s')

func = (1 / 16) * du ** 4 - 9 * u
interval = (0, 3)

if __name__ == '__main__':
    subs_dict = {
        u: u + v * s,
        du: du + dv * s,
    }
    first_derivative = var_calc.time_dependent.functions.diff_directional(func, subs_dict, s)
    split_symbols = [du ** 3 * dv, du * dv, v]
    print_functions.var_calc.by_components(first_derivative, split_symbols,
                                                      'First directional derivative dF(u, v)')

    subs_dict = {
        u: u + w * s,
        du: du + dw * s,
    }
    second_derivative = var_calc.time_dependent.functions.diff_directional(first_derivative, subs_dict, s)
    split_symbols = [du ** 2 * dv * dw, dv * dw, v, w]
    print_functions.var_calc.by_components(second_derivative, split_symbols,
                                                      'Second directional derivative d2F(u, v, w)')

    print_functions.base.separator1()
    try:
        if second_derivative.coeff(du ** 2 * dv * dw) >= 0:
            print('Legendr condition is satisfied.\nd2F(u, v, w) >= 0')
        else:
            print('Legendr condition is not satisfied. d2F(u, v, w) < 0')
    except Exception as e:
        print('Failed to check legendr condition. Error:', e)
