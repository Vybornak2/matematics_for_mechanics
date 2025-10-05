import sympy as sp

import print_functions

x, y, v1, v2 = sp.symbols('x y v1 v2')

F = 14 * x ** 3 + 15 * y ** 2 + sp.sin(14 * x + 1 * y)

directional_derivative_F = sp.diff(F, x)*v1 + sp.diff(F, y)*v2
print_functions.var_calc.by_components(directional_derivative_F, [v1, v2], 'dF(A, v)')
