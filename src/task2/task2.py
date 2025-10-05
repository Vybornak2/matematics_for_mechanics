import numpy as np
from numpy import sqrt

import print_functions

s2 = sqrt(2)
s3 = sqrt(3)

L_e1 = np.array([1, 2, 4])
L_e2 = np.array([-4, 1, 4])
L_e3 = np.array([2, 1, 4])

L = np.array([L_e1, L_e2, L_e3])

x = np.array([2, 2, 3])
Lx = x @ L

print_functions.base.separator1()
print(f'L(x) =')
for component in Lx:
    print(np.round(component, 4))
