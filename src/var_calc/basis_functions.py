import sympy as sp


from var_calc.time_dependent.symbols import t
from var_calc.time_dependent.symbols import dv
from var_calc.time_dependent.symbols import dw


def get_derivatives(ta, tb):
    h = (tb - ta) / 3
    alpha = 1 / h
    basis_functions = {
        (ta, ta + h): (alpha, 0),
        (ta + h, ta + 2 * h): (-alpha, alpha),
        (ta + 2 * h, tb): (0, -alpha),
    }
    return basis_functions


def get_second_derivatives(second_derivative, basis_functions_derivatives):
    dF = []
    _indexes = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for dir1, dir2 in _indexes:
        _df = sp.Integer(0)
        for (t1, t2), _basis_functions in basis_functions_derivatives.items():
            _variable = second_derivative
            _variable = _variable.subs(dv, _basis_functions[dir1])
            _variable = _variable.subs(dw, _basis_functions[dir2])
            _variable = sp.integrate(_variable, (t, t1, t2))
            _df += _variable
        dF.append(_df)
    return dF
