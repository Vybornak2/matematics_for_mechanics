import sympy as sp

x, f, g = sp.symbols('x f g', real=True)


def c_2(func1, func2, interval):
    """Dot product C_2 = integral f(x)*g(x) for x in interval"""
    dp = sp.integrate(func1 * func2, (x, interval[0], interval[1]))
    dp = dp.evalf()
    return dp.round(4)


def c_12(func1, func2, interval):
    """Dot product C^1,2 = integral f(x)*g(x) + f'(x)*g'(x) for x in interval"""
    func1_derivative = func1.diff(x)
    func2_derivative = func2.diff(x)
    dp = sp.integrate(func1 * func2 + func1_derivative * func2_derivative, (x, interval[0], interval[1]))
    dp = dp.evalf()
    return dp.round(4)
