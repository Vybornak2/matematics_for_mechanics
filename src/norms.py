import sympy as sp

x, f, g = sp.symbols('x f g', real=True)


def _get_max_abs_distance(func, interval):
    d0 = func.subs(x, interval[0])
    d1 = func.subs(x, interval[1])

    # local maxima
    d_prime = func.diff(x)
    d_prime_roots = sp.solve(d_prime, x)

    values = [d0, d1]

    if len(d_prime_roots) == 0:
        # No local maxima found
        pass
    elif (interval_roots := [root for root in d_prime_roots if interval[0] <= root <= interval[1]]) == 0:
        # No local maxima found in interval
        pass
    else:
        # Local maxima found in interval
        values.extend([func.subs(x, root) for root in interval_roots])
    values = [sp.Abs(d) for d in values]
    return max(values)


def c_0(func, interval):
    """Norm C^0 = max(|f(x)|) for x in interval"""
    norm = _get_max_abs_distance(func, interval)
    norm = norm.evalf()
    return norm.round(4)


def c_1(func, interval):
    """Norm C^1 = max(|f(x)|) + max(|f'(x)|) for x in interval"""
    f_prime = func.diff(x)
    norm = _get_max_abs_distance(func, interval) + _get_max_abs_distance(f_prime, interval)
    norm = norm.evalf()
    return norm.round(4)


def c_integral(func, exponent, interval):
    """Norm C_exponent = (integral |f(x)|^exponent)^(1/exponent) for x in interval"""
    norm = sp.integrate((sp.Abs(func)) ** exponent, (x, interval[0], interval[1])) ** (1 / exponent)
    norm = norm.evalf()
    return norm.round(4)


def c_integral_12(func, interval):
    """Norm C^1,2 = (integral(|f(x)|^2 + |f'(x)|^2))^0.5 for x in interval"""
    f_prime = func.diff(x)
    norm = sp.integrate((sp.Abs(func)) ** 2 + (sp.Abs(f_prime)) ** 2, (x, interval[0], interval[1])) ** 0.5
    norm = norm.evalf()
    return norm.round(4)
