import sympy as sp

import print_functions

x, y, z = sp.symbols('x y z')

u = sp.Matrix([
    1.2 * x * y - 1.2 * z,
    4 * x * z,
    3 * y * z - 1.2 * x * y
])

basis = sp.Matrix([x, y, z])
e = sp.Matrix([[0, 0, 0], [0, 0, 0], [0, 0, 0]])

for i in range(3):
    for j in range(3):
        e[i, j] = (0.5 * (sp.diff(u[i], basis[j]) + sp.diff(u[j], basis[i]))).simplify()

print_functions.base.separator1()
print_functions.tenzor.symbolic_matrix(e)
