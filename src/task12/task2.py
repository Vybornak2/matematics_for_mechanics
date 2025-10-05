from var_calc.approx.symbols import x, dx, d2x, s, v, dv, d2v, w, dw, d2w
from var_calc.time_dependent.functions import diff_directional
from var_calc.approx.functions import get_basis_functions_derivatives, get_basis_functions_second_derivatives, \
    get_p_q_derivatives
import print_functions

import sympy as sp

if __name__ == '__main__':
    functional = (
            sp.Rational('0.2') * dx ** 2
            - 3 * x
    )

    ta, tb = sp.Integer(0), sp.Rational('1.5')
    fi_a = fi_b = 0

    print_functions.var_calc.functional(functional)

    subs_dict = {
        x: x + v * s,
        dx: dx + dv * s,
        d2x: d2x + d2v * s,
    }
    first_derivative = diff_directional(functional, subs_dict, s)

    split_symbols = [dx * dv, x * v, v]
    print_functions.var_calc.by_components(first_derivative, split_symbols, 'First derivative')

    subs_dict = {
        x: x + w * s,
        dx: dx + dw * s,
        d2x: d2x + d2w * s,
    }
    second_derivative = diff_directional(first_derivative, subs_dict, s)

    split_symbols = [dv * dw, v * w, x * v, x * w]
    print_functions.var_calc.by_components(second_derivative, split_symbols, 'Second derivative')

    basis_functions_derivatives, h = get_basis_functions_derivatives(ta, tb)
    print_functions.var_calc.basis_functions_derivatives(basis_functions_derivatives)

    basis_functions_second_derivatives = get_basis_functions_second_derivatives(second_derivative,
                                                                                basis_functions_derivatives)
    print_functions.var_calc.basis_functions_second_derivatives(basis_functions_second_derivatives)

    p_q_derivatives, p, q = get_p_q_derivatives(first_derivative, basis_functions_derivatives, h)
    print_functions.var_calc.p_q_derivatives(p_q_derivatives)

    solutions = sp.solve(p_q_derivatives, (p, q))
    print_functions.base.print_dict('p, q solution', solutions)
