import numpy as np

from print_functions.base import separator2


def matrix(A, decimals=4):
    for i, column in enumerate(A.T):
        separator2()
        print(f'Column {i + 1}:')
        for component in column:
            print(np.round(component, decimals))
    print()


def symbolic_matrix(A):
    n = A.rank()
    for i in range(n):
        separator2()
        print(f'Column {i + 1}:')
        for j in range(n):
            print(A[n * i + j])
    print()


def vector(v):
    for component in v:
        print(np.round(component, 4))
    print()
