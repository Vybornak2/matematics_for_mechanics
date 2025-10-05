import sympy as sp

import var_calc
import print_functions

t, x, dx = sp.symbols('t x dx')
u, du = sp.symbols('u du')
v, dv = sp.symbols('v dv')
s = sp.symbols('s')

func = ((40 / 20) * x + (7 / 20)) * du ** 2 - (5 * x + 2) * u
interval = (3, 9)

subs_dict = {
    u: u + v * s,
    du: du + dv * s,
}
derivative = var_calc.time_dependent.functions.diff_directional(func, subs_dict, s)

split_symbols = [du*dv, u*v, v]
print_functions.var_calc.by_components(derivative, split_symbols, 'Directional derivative')
