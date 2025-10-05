import numpy as np

import print_functions

u = np.array([
    [0.015, 0.020, 0.030],
    [0.045, 0.005, 0.010],
    [0.025, 0.025, 0.030]
])


e = np.zeros((3, 3))
e = 1 / 2 * (u + u.T).round(4)
print_functions.base.separator1()
print('Small deformation tensor:')
print_functions.tenzor.matrix(e)

E = e.copy()
for i in range(3):
    for j in range(3):
        for k in range(3):
            E[i, j] += 0.5 * u[k, i] * u[k, j]
print_functions.base.separator1()
print('Finite deformation tensor:')
print_functions.tenzor.matrix(E, 8)
