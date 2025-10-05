import sympy as sp

import print_functions
import dot_products
import norms

x, f, g = sp.symbols('x f g', real=True)


if __name__ == '__main__':
    f = 3 * x + 8
    g = 1 * x ** 2 + 4 * x
    h = 1
    interval = (0, 5)

    dp = dot_products.c_2(f, h, interval)
    print_functions.base.separator1()
    print('Dot product in C_2 (f(x), h(x))=\n', dp)

    dp = dot_products.c_2(f, g, interval)
    print_functions.base.separator1()
    print('Dot product in C_2 (f(x), g(x))=\n', dp)

    dp = dot_products.c_12(f, g, interval)
    print_functions.base.separator1()
    print('Dot product in C^12 (f(x), g(x))=\n', dp)

    norm = norms.c_integral(f, 2, interval)
    dp = sp.sqrt(dot_products.c_2(f, f, interval)).round(4)
    print_functions.base.separator1()
    print('Norm - dot product relation - || f(x) || == (f(x), f(x)) ^ 0.5')
    print('|| f(x) || = ', norm)
    print('(f(x), f(x)) ^ 0.5 = ', dp)
    if norm == dp:
        print('Norm - dot product relation holds')


