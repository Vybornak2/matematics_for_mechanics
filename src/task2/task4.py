import numpy as np
from numpy import sqrt

import print_functions.base

s2 = sqrt(2)
s3 = sqrt(3)

L = np.array([
    [0, -1, 2],
    [0, -1, 4],
    [0, 2, 2]
])


print_functions.base.separator1()
print('L*:')
print(L.T)
print()


L_asym = (L - L.T) / 2
print_functions.base.separator1()
print('L_asym:')
print(L_asym)
print_functions.tenzor.matrix(L_asym)


L_sym = (L + L.T) / 2
print_functions.base.separator1()
print('L_sym:')
print(L_sym)
print_functions.tenzor.matrix(L_sym)


