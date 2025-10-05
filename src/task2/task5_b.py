import sympy as sp

import print_functions
import tenzor_diff

x, y, z = sp.symbols('x y z')

f = sp.Matrix([
    x ** 3 + 2 * y ** 2,
    2 * y ** 3 + 3 * z ** 2,
    z ** 4 - x ** 2
])

rot_f = tenzor_diff.rot(f)
print_functions.base.separator1()
print('Rotation of f:')
for component in rot_f:
    print(component)


div_rot_f = tenzor_diff.div(rot_f)
print_functions.base.separator1()
print('Divergence of rotation of f:')
print(div_rot_f)


div_f = tenzor_diff.div(f)
print_functions.base.separator1()
print('Divergence of f:')
print(div_f)

