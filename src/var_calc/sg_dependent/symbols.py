from sympy import symbols, Function, diff

sg1, sg2 = symbols('sg1 sg2')
x = Function('x')(sg1, sg2)

dx_sg1 = diff(x, sg1)
dx_sg2 = diff(x, sg2)

d2x_sg1 = diff(dx_sg1, sg1)
d2x_sg2 = diff(dx_sg2, sg2)
d2x_sg1_sg2 = diff(dx_sg1, sg2)
d2x_sg2_sg1 = diff(dx_sg2, sg1)

s = symbols('s')

v = Function('v')(sg1, sg2)
dv_sg1 = diff(v, sg1)
dv_sg2 = diff(v, sg2)
d2v_sg1 = diff(dv_sg1, sg1)
d2v_sg2 = diff(dv_sg2, sg2)