import sympy as sp

from .symbols import t, x, dx, d2x, d3x
from .symbols import s, v, dv, d2v, d3v


def get_extrema(equation, f_dx, ta, tb):
    xa = sp.solve(f_dx, dx)
    solution = sp.dsolve(equation)
    diff_solution = sp.diff(solution.rhs, t)
    constants = sp.symbols('C1 C2')
    boundary_conditions = [
        diff_solution.subs(t, ta) - xa[0],
        diff_solution.subs(t, tb) - xa[0],
    ]
    constants_values = sp.solve(boundary_conditions, constants)
    solution_with_constants = solution.rhs.subs(constants_values)
    return solution_with_constants


def get_conjugate_points(jacobi_eq):
    initial_conditions = {
        v.subs(t, 0): 0,
        dv.subs(t, 0): 1
    }
    solution = sp.dsolve(sp.Eq(jacobi_eq, 0), v, ics=initial_conditions)
    conjugate_points = sp.solve(solution.rhs, t)
    conjugate_points = [point for point in conjugate_points if point > 0]
    smallest_positive_conjugate_point = min(conjugate_points) if conjugate_points else 999999
    return smallest_positive_conjugate_point
