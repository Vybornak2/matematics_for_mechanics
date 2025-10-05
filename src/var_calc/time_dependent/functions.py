import sympy as sp


def diff_directional(functional, subs_dict, step_variable):
    for key, value in subs_dict.items():
        functional = functional.subs(key, value)
    functional = functional.simplify()
    functional = sp.diff(functional, step_variable)
    functional = functional.subs(step_variable, 0)
    functional = functional.simplify()
    return functional
