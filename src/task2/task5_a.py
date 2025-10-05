import sympy as sp

import print_functions
import tenzor_diff

x, y, z = sp.symbols('x y z')

f = sp.exp(4 * x + 2 * y ** 2 + 1 * z)


grad_f = tenzor_diff.grad(f)
print_functions.base.separator1()
print('Gradient of f:')
for component in grad_f:
    print(component)


rot_f = tenzor_diff.rot(grad_f)
print_functions.base.separator1()
print('Rotation of grad_f:')
print('Should be zero!')
for component in rot_f:
    print(component)


div_grad_f = tenzor_diff.div(grad_f)
print_functions.base.separator1()
print('Divergence of gradient of f:')
print(div_grad_f.simplify())
