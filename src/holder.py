import sympy as sp
import norms

import print_functions

p = sp.symbols('p')
x = sp.symbols('x', real=True)

p_zadani = 2.5
jmenovatel = 3
func = x ** (1 / jmenovatel)
interval = [0, 8]

n = 1 / (1 - 1 / p)

print_functions.base.separator1()
print('n:')
print(n)

n = n.subs(p, p_zadani)
print_functions.base.separator1()
print('n:')
print(n)

Lp_norm = norms.c_integral(func, p_zadani, interval)
print_functions.base.separator1()
print('Lp norm:')
print(Lp_norm)

Ln_norm = norms.c_integral(func, n, interval)
print_functions.base.separator1()
print('Ln norm:')
print(Ln_norm)

t = sp.symbols('t', real=True)
ci = (t ** (n * 1 / jmenovatel + 1)) / (n * 1 / jmenovatel + 1)
c = (ci.subs(t, interval[1]) - ci.subs(t, interval[0])) ** (1 / n)
print_functions.base.separator1()
print('c:')
print(c.round(4))
