import numpy as np
from numpy import sqrt

import print_functions


s2 = sqrt(2)
s3 = sqrt(3)

A = np.array([
    [1/2, -s3/4, 3/4],
    [0/2, s3/2, 1/2],
    [-s3/2, -1/4, s3/4]
])


print_functions.base.separator1()
detA = np.linalg.det(A)
print('det(A):')
print('\t', np.round(detA, 4))
print()


print_functions.base.separator1()
if detA == 0:
    print('A is not invertible')
    print()
else:
    print('A.T * A:')
    print(np.round(A @ A.T, 4))
    print()
    print('A^-1 - A.T:')
    print(np.round(np.linalg.inv(A) - A.T, 4))
    print()


for i in range(3):
    basis_vector = np.zeros(3)
    basis_vector[i] = 1
    vector = A @ basis_vector
    print_functions.base.separator1()
    print(f'e{i+1}=')
    print_functions.base.separator2()
    for component in vector:
        print(np.round(component, 4))
    print()


for i in range(3):
    basis_vector = np.zeros(3)
    basis_vector[i] = 1
    vector = A.T @ basis_vector
    print_functions.base.separator1()
    print(f'e{i+1}\'=')
    print_functions.base.separator2()
    for component in vector:
        print(np.round(component, 4))
    print()

# was in test
print_functions.base.separator1()
print('Test question')
print('L\' =')
L = np.array([5, 1, 3])
L_ = A @ L
for component in L_:
    print(np.round(component, 4))
