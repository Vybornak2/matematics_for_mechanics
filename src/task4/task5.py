import sympy as sp

import norms
import print_functions

x, f, g = sp.symbols('x f g', real=True)

if __name__ == "__main__":
    f = sp.Rational(9 / 9) * x - 8
    g = 1 - sp.Rational(9 / 9) * x
    interval = [0, 9]

    func = f - g
    print(func)

    print_functions.base.separator1()
    c_0 = norms.c_0(func, interval)
    print("Distance in C (C^0) =\n", c_0)

    print_functions.base.separator1()
    c_1 = norms.c_1(func, interval)
    print("Distance in C^1 =\n", c_1)

    print_functions.base.separator1()
    c_1_integral = norms.c_integral(func, 1, interval)
    print("Distance in C_1 =\n", c_1_integral)

    print_functions.base.separator1()
    c_2_integral = norms.c_integral(func, 2, interval)
    print("Distance in C_2 =\n", c_2_integral)

    print_functions.base.separator1()
    c_integral_12 = norms.c_integral_12(func, interval)
    print("Distance in C^1,2 =\n", c_integral_12)
