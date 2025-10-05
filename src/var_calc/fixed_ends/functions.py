import sympy as sp

from .symbols import t, x, dx, d2x, d3x
from .symbols import s, v, dv, d2v, d3v
from .symbols import x1, dx1, d2x1
from .symbols import x2, dx2, d2x2


def get_euler_eq(functional):
    f_x = sp.diff(functional, x)
    f_dx = sp.diff(functional, dx)
    equation = f_x - sp.diff(f_dx, t)
    return equation


def get_euler_eq_multivar(functional):
    f_x1 = sp.diff(functional, x1)
    f_dx1 = sp.diff(functional, dx1)
    f_x2 = sp.diff(functional, x2)
    f_dx2 = sp.diff(functional, dx2)
    equation1 = f_x1 - sp.diff(f_dx1, t)
    equation2 = f_x2 - sp.diff(f_dx2, t)
    return equation1, equation2


def get_euler_poission_components(functional):
    return {
        'f_x': sp.diff(functional, x),
        'f_dx': -sp.diff(functional, dx),
        'f_d2x': sp.diff(functional, d2x),
        'f_d3x': -sp.diff(functional, d3x),
    }


def get_euler_poisson_eq(f_x, f_dx, f_d2x, f_d3x):
    return f_x + sp.diff(f_dx, t) + sp.diff(f_d2x, t, t) + sp.diff(f_d3x, t, t, t)


def k_matrix(functional):
    f_d2x1 = sp.diff(functional, dx1, dx1)
    f_d2x2 = sp.diff(functional, dx2, dx2)
    f_dx1_dx2 = sp.diff(functional, dx1, dx2)
    k = sp.symarray('k', (2, 2))
    k[0, 0] = f_d2x1
    k[0, 1] = f_dx1_dx2
    k[1, 0] = f_dx1_dx2
    k[1, 1] = f_d2x2
    return k


def get_jacobi_eq(functional):
    """Returns P, Q, Jacobi equation for given functional"""
    f_x_x = sp.diff(functional, (x, 2))
    f_x_dx = sp.diff(functional, x, dx)
    f_dx_dx = sp.diff(functional, (dx, 2))

    P = f_dx_dx
    Q = f_x_x - sp.diff(f_x_dx, t)
    equation = Q * v - sp.diff(P * dv, t)
    return P, Q, equation


def legendr_condition_interval(P):
    return sp.solve(P)


def get_extrema(equation, boundary_conditions):
    solution = sp.dsolve(equation, x, ics=boundary_conditions)
    return solution.rhs


def check_legendr_conditions(functional):
    f_d2x = sp.diff(functional, dx, dx)
    try:
        if f_d2x < 0:
            return False
        else:
            return True
    except TypeError:
        return f_d2x


def get_conjugate_points(jacobi_eq, boundary_conditions):
    jacobi_solution = sp.dsolve(jacobi_eq, v, ics=boundary_conditions).rhs
    conjugate_points = sp.solve(sp.Eq(jacobi_solution, 0), t)
    if len(conjugate_points) == 1 and conjugate_points[0] == 0:
        return [999999]
    return conjugate_points


def get_convex_range(euler_poisson_components):
    roots1 = sp.solve(euler_poisson_components['f_d3x'], t)
    roots2 = sp.solve(euler_poisson_components['f_d2x'], t)
    roots = [root.evalf() for root in roots1 + roots2 if root != 0]
    roots.sort()
    return roots




