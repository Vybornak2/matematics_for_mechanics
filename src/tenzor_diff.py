import sympy as sp

x, y, z = sp.symbols('x y z')


def rot(vector):
    rot_f = sp.Matrix([sp.diff(vector[2], y) - sp.diff(vector[1], z),
                       sp.diff(vector[0], z) - sp.diff(vector[2], x),
                       sp.diff(vector[1], x) - sp.diff(vector[0], y)])
    return rot_f


def div(vector):
    div_f = sp.diff(vector[0], x) + sp.diff(vector[1], y) + sp.diff(vector[2], z)
    return div_f


def grad(scalar_f):
    grad_f = sp.Matrix([sp.diff(scalar_f, x), sp.diff(scalar_f, y), sp.diff(scalar_f, z)])
    return grad_f

