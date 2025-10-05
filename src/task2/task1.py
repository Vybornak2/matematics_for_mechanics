import numpy as np
from numpy import sqrt

import print_functions

s2 = sqrt(2)
s3 = sqrt(3)

e1 = np.array([s3/2, 0, -1/2])
e2 = np.array([-1/4, s3/2, -s3/4])
e3 = np.array([s3/4, 1/2, 3/4])

norm_e1 = np.round(np.linalg.norm(e1, 2), 4)
norm_e2 = np.round(np.linalg.norm(e2, 2), 4)
norm_e3 = np.round(np.linalg.norm(e3, 2), 4)

print_functions.base.separator1()
print(f'norm(e1) = {norm_e1}')
print(f'norm(e2) = {norm_e2}')
print(f'norm(e3) = {norm_e3}')

transform_matrix_b_to_a = np.array([e1, e2, e3])
A_A_T = np.round(transform_matrix_b_to_a @ transform_matrix_b_to_a.T, 4)
print_functions.base.separator1()
print('A.T * A:')
print(A_A_T)

transform_matrix_a_to_b = transform_matrix_b_to_a.T
print_functions.base.separator1()
print('Transform matrix a to b:')
print_functions.tenzor.matrix(transform_matrix_a_to_b)




