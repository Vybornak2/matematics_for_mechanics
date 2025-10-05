import sympy as sp

import print_functions

x = sp.Symbol('x')
y = sp.Function('y')(x)
dy = sp.Derivative(y, x)


if __name__ == '__main__':
    func = -4 * y + 0 * x + 0
    x0 = 1
    y0 = 5

    differential_equation = sp.Eq(sp.Derivative(y, x), func)
    initial_conditions = {y.subs(x, x0): y0}
    solution = sp.dsolve(differential_equation, y, ics=initial_conditions)
    solution = solution.simplify()

    print_functions.base.separator1()
    print('Solution:')
    print(solution.rhs)


