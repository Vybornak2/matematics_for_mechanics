import sympy as sp

import print_functions

x = sp.symbols('x')


# variant 1: Au = u''
c = - 1
# a, b = 1 * sp.pi, 2 * sp.pi
a, b = 3, 8

# variant 2: Au = - u''
# c = 1
# a, b = 5, 9
# a, b = 2 * sp.pi, 3 * sp.pi

eigenvalues = []
eigenfunctions = []
for n in range(1, 5):
    omega = n * sp.pi / (b - a)
    lambda_n = c * omega ** 2
    u_n = sp.sin(omega * (x - a))

    eigenvalues.append(lambda_n)
    eigenfunctions.append(u_n)

print_functions.base.separator1()
print(f"Lambda {1} =\n {eigenvalues[0]}")
print(f"u_{1}(x) =\n {eigenfunctions[0]}")

print_functions.base.separator1()
print(f"Lambda 2, 3, 4 =")
for i in range(1, len(eigenvalues)):
    print(eigenvalues[i])
