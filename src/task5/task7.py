import sympy as sp

import norms
import print_functions

x, f, g = sp.symbols('x f g', real=True)


functional = 1 * x ** 2 - 0 * x - 36
interval = (-10, 10)


if __name__ == "__main__":
    c_0 = norms.c_0(functional, interval)
    c_1 = norms.c_1(functional, interval)
    c_1_integral = norms.c_integral(functional, 1, interval)
    c_2_integral = norms.c_integral(functional, 2, interval)
    c_integral_12 = norms.c_integral_12(functional, interval)
    norm_dict = {
        'C': c_0,
        'C^1': c_1,
        'C_1': c_1_integral,
        'C_2': c_2_integral,
        'C^1,2': c_integral_12,
    }

    print_functions.base.separator1()
    print('f(x) =', functional)
    print_functions.base.print_dict('Norms in different spaces', norm_dict)


