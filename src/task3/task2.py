import numpy as np

import print_functions

s5 = np.sqrt(5)

L_a = np.array([
    [8, 2, 0],
    [2, 4, -1],
    [0, -1, 8]
])

e1_ = np.array([1/s5, 0, 2/s5])


e2_ = np.array([0, 1, 0])
e3_ = np.array([e1_[2], 0, -e1_[0]])

transform_matrix_b_to_a = np.array([e1_, e2_, e3_])
transform_matrix_a_to_b = transform_matrix_b_to_a.T

L_b = transform_matrix_a_to_b.T @ L_a @ transform_matrix_a_to_b
print_functions.base.separator1()
print('L_b = \n', L_b.round(4))

L_e1_ = L_b @ np.array([1, 0, 0])
L_e2_ = L_b @ np.array([0, 1, 0])
L_e3_ = L_b @ np.array([0, 0, 1])

print_functions.base.separator1()
print('L_e1_ =')
print_functions.tenzor.vector(L_e1_)

print_functions.base.separator1()
print('L_e2_ =')
print_functions.tenzor.vector(L_e2_)

print_functions.base.separator1()
print('L_e3_ =')
print_functions.tenzor.vector(L_e3_)

eigvals, eigvecs = np.linalg.eig(L_b)
eigvals.sort()
print('Eigenvalues:')
print_functions.tenzor.vector(eigvals)
