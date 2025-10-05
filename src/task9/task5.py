import sympy as sp

import var_calc
import print_functions

t, x, dx, u, du, d2u, v, dv, w, dw, s, c = sp.symbols('t x dx u du d2u v dv w dw s c')

functional = (1 / 2) * du ** 2 - 14 * u
interval = (5, 7)

u_func = c * (- x ** 2 + 12 * x - 35)


def get_c_constant_solution(functional, u_func):
    u1 = sp.Function('u1')(x)
    du1 = sp.Derivative(u1, x)
    d2u1 = sp.Derivative(du1, x)
    functional = functional.subs(u, u1).subs(du, du1).subs(d2u, d2u1)
    euler_eq = functional.diff(u1) - functional.diff(du1).diff(x)
    subs_dict = {
        d2u1: sp.diff(u_func, (x, 2)),
        du1: sp.diff(u_func, x),
        u1: u_func,
    }
    for key, value in subs_dict.items():
        euler_eq = euler_eq.subs(key, value)
    c_constant = sp.solve(euler_eq, c)
    return c_constant[0]


if __name__ == '__main__':
    subs_dict = {
        u: u + v * s,
        du: du + dv * s,
    }
    first_derivative = var_calc.time_dependent.functions.diff_directional(functional, subs_dict, s)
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

    print_functions.base.separator1()
    c_constant = get_c_constant_solution(functional, u_func)
    print('C constant:\n\t', c_constant)
