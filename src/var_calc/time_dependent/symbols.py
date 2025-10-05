from sympy import symbols, Function, Derivative

t = symbols('t')

x = Function('x')(t)
dx = Derivative(x, t)
d2x = Derivative(x, t, 2)
d3x = Derivative(x, t, 3)
d4x = Derivative(x, t, 4)

y = Function('y')(t)
dy = Derivative(y, t)
d2y = Derivative(y, t, 2)
d3y = Derivative(y, t, 3)

s = symbols('s')

v = Function('v')(t)
dv = Derivative(v, t)
d2v = Derivative(v, t, 2)
d3v = Derivative(v, t, 3)
d4v = Derivative(v, t, 4)

w = Function('w')(t)
dw = Derivative(w, t)
d2w = Derivative(w, t, 2)
d3w = Derivative(w, t, 3)
d4w = Derivative(w, t, 4)

x1 = Function('x1')(t)
dx1 = Derivative(x1, t)
d2x1 = Derivative(x1, t, 2)

x2 = Function('x2')(t)
dx2 = Derivative(x2, t)
d2x2 = Derivative(x2, t, 2)