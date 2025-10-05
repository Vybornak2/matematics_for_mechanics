import sympy as sp

import norms
import print_functions

x, f, g = sp.symbols('x f g', real=True)


def print_norms(func, interval):
    c_0 = norms.c_0(func, interval)
    c_1 = norms.c_1(func, interval)
    c_1_integral = norms.c_integral(func, 1, interval)
    c_2_integral = norms.c_integral(func, 2, interval)
    c_integral_12 = norms.c_integral_12(func, interval)
    norm_dict = {
        'C': c_0,
        'C^1': c_1,
        'C_1': c_1_integral,
        'C_2': c_2_integral,
        'C^1,2': c_integral_12,
    }
    print_functions.base.print_dict('Norms in different spaces', norm_dict)


if __name__ == "__main__":
    f = 6 * x ** 2 - 2
    g = 4 * x + 9
    interval = (-1, 1)

    func = f - g

    print_functions.base.separator1()
    print('f(x) =', f)
    print_norms(f, interval)

    print_functions.base.separator1()
    print('g(x) =', g)
    print_norms(g, interval)

    print_functions.base.separator1()
    print('Distance d(f,g) =')
    print_norms(func, interval)
