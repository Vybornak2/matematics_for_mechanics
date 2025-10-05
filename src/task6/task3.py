import sympy as sp

import print_functions

x, y = sp.symbols('x y', real=True)

func_constant = 5
func_sin = sp.sin(2 * sp.pi * y)


def k_operator(func):
    bounds1 = (0, x)
    bounds2 = (x, 1)
    k1 = y * (1 - x)
    k2 = x * (1 - y)
    v = (sp.integrate(k1 * func, (y, *bounds1))
         + sp.integrate(k2 * func, (y, *bounds2)))
    v = v.simplify()
    return v


if __name__ == '__main__':
    v = k_operator(func_constant)
    print_functions.base.separator1()
    print(f'K({func_constant}) =\n{v}')

    v = k_operator(func_sin)
    print_functions.base.separator1()
    print(f'K({func_sin}) =\n{v}')
