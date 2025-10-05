import sympy as sp

import print_functions

x, y, v1, v2, w1, w2 = sp.symbols('x y v1 v2 w1 w2')

F = (
        sp.Rational(5.5) * x ** 2
        - 11 * x
        + sp.Rational(5.5) * y ** 2
        - 11 * y
        + 4
)

first_derivative = sp.diff(F, x) * v1 + sp.diff(F, y) * v2
print_functions.var_calc.by_components(first_derivative, [v1, v2], 'dF(A, v)')

roots = sp.solve([first_derivative.coeff(v1), first_derivative.coeff(v2)], [x, y])
print_functions.base.print_dict('Roots', roots)

second_derivative = sp.diff(first_derivative, x) * w1 + sp.diff(first_derivative, y) * w2
print_functions.var_calc.by_components(second_derivative, [v1 * w1, w1 * v2, w2 * v1, w2 * v2], 'dF(A,v, w)')

