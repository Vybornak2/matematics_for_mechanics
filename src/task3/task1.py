import sympy as sp

import print_functions
from pprint import pprint

k_e1 = 2
k_e2 = 3
k_e3 = 3
k_e1_e2 = 4
k_e1_e3 = 4
k_e2_e3 = 4

q11, q22, q33, q12, q13, q23 = sp.symbols('q11 q22 q33 q12 q13 q23')

Q_symbolic = sp.Matrix([[q11, q12, q13], [q12, q22, q23], [q13, q23, q33]])

e1 = sp.Matrix([1, 0, 0])
e2 = sp.Matrix([0, 1, 0])
e3 = sp.Matrix([0, 0, 1])

eq1 = sp.Eq((e1.T * Q_symbolic * e1)[0], k_e1)
eq2 = sp.Eq((e2.T * Q_symbolic * e2)[0], k_e2)
eq3 = sp.Eq((e3.T * Q_symbolic * e3)[0], k_e3)
# eq4 = sp.Eq((e1.T @ Q_symbolic @ e2)[0], (k_e1_e2 - k_e1 - k_e2) / 2)
# eq5 = sp.Eq((e1.T @ Q_symbolic @ e3)[0], (k_e1_e3 - k_e1 - k_e3) / 2)
# eq6 = sp.Eq((e2.T @ Q_symbolic @ e3)[0], (k_e2_e3 - k_e2 - k_e3) / 2)

# alternatively
eq4 = sp.Eq(((e1 + e2).T * Q_symbolic * (e1 + e2))[0], k_e1_e2)
eq5 = sp.Eq(((e1 + e3).T * Q_symbolic * (e1 + e3))[0], k_e1_e3)
eq6 = sp.Eq(((e2 + e3).T * Q_symbolic * (e2 + e3))[0], k_e2_e3)

solutions = sp.solve((eq1, eq2, eq3, eq4, eq5, eq6), (q11, q22, q33, q12, q13, q23))

Q = Q_symbolic.subs(solutions)
print('Quadratic form matrix:')
pprint(Q)

print_functions.base.separator1()
print('a(e1, e1) = \n', (e1.T @ Q @ e1)[0])
print('a(e2, e2) = \n', (e2.T @ Q @ e2)[0])
print('a(e3, e3) = \n', (e3.T @ Q @ e3)[0])

print_functions.base.separator1()
print('a(e1, e2) = \n', (e1.T @ Q @ e2)[0])
print('a(e1, e3) = \n', (e1.T @ Q @ e3)[0])
print('a(e2, e3) = \n', (e2.T @ Q @ e3)[0])
