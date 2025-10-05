import numpy as np
from numpy import sqrt

import print_functions

s2 = sqrt(2)
s3 = sqrt(3)

A = np.array([
    [s3/2, 1/4, -s3/4],
    [-1/2, s3/4, -3/4],
    [0/1, s3/2, 1/2]
])

L_a = np.array([-2, -2, 5])


print_functions.base.separator1()
detA = np.linalg.det(A)
print('det(A):')
print('\t', np.round(detA, 4))


L_b = A @ L_a
print_functions.base.separator1()
print('L_b =')
for component in L_b:
    print(np.round(component, 4))

