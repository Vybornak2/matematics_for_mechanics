import sympy as sp

from .symbols import t, x, dx, d2x, d3x
from .symbols import s, v, dv, d2v, d3v
from .symbols import w, dw, d2w, d3w


def approx_solution(equations, x0, xn, xa, xb):
    eqs = []
    for eq in equations:
        eq = eq.subs(x0, xa)
        eq = eq.subs(xn, xb)
        eqs.append(eq)

    solution = sp.solve(eqs)
    return solution


def euler_approx(func, Xi, ta, tb):
    discrete_functional = sp.Integer(0)
    h = sp.Rational((tb - ta), (len(Xi) - 1))
    for i in range(len(Xi) - 1):
        func_i = func.subs(dx, (Xi[i + 1] - Xi[i]) / h)
        func_i = func_i.subs(x, Xi[i])
        discrete_functional += func_i

    equations = []
    for xi in Xi[1:-1]:
        eq = sp.diff(discrete_functional, xi)
        equations.append(eq.simplify())

    return equations


def get_basis_functions_derivatives(ta, tb):
    h = (tb - ta) / 3
    alpha = 1 / h
    basis_functions = {
        (ta, ta + h): (alpha, 0),
        (ta + h, ta + 2 * h): (-alpha, alpha),
        (ta + 2 * h, tb): (0, -alpha),
    }
    return basis_functions, h


def get_basis_functions_second_derivatives(second_derivative, basis_functions_derivatives):
    dF = []
    indexes = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for dir1, dir2 in indexes:
        df = sp.Integer(0)
        for (t1, t2), _basis_functions in basis_functions_derivatives.items():
            var = second_derivative
            var = var.subs(dv, _basis_functions[dir1])
            var = var.subs(dw, _basis_functions[dir2])
            var = sp.integrate(var, (t, t1, t2))
            df += var
        dF.append(df)
    return dF


def get_p_q_derivatives(first_derivative, basis_functions_derivatives, h):
    p, q = sp.symbols('p q')
    dF = []
    ids = [0, 1]
    v_koef = first_derivative.coeff(v)
    for basis_function_id in ids:
        df = sp.Integer(0)
        for (t1, t2), derivatives in basis_functions_derivatives.items():
            var = first_derivative
            var = var.subs(dx, p * derivatives[0] + q * derivatives[1])
            var = var.subs(dv, derivatives[basis_function_id])
            var = var.subs(v, sp.Integer(0))
            var = sp.integrate(var, (t, t1, t2))
            df += var
        df += v_koef * (1 / 2 * 2 * h * 1)
        dF.append(df)
    return dF, p, q


def define_steps(n):
    return [sp.Symbol(f'x{i}') for i in range(n + 1)]
