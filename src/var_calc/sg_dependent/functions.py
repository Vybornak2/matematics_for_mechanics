from sympy import diff

from .symbols import sg1, sg2, x, dx_sg1, dx_sg2


def get_euler_ostrograd_eq(functional):
    f_x = diff(functional, x)
    p1 = diff(functional, dx_sg1)
    p2 = diff(functional, dx_sg2)
    diff1 = diff(p1, sg1)
    diff2 = diff(p2, sg2)
    equation = f_x - diff(p1, sg1) - diff(p2, sg2)
    equation = equation.simplify()
    return equation
