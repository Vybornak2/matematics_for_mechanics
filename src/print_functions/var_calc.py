import pandas as pd
from itertools import count
import sympy as sp

from print_functions.base import separator1, separator2, print_dict


pd.set_option('display.show_dimensions', False)


def __print_components(components: pd.DataFrame):
    separator2()
    for column in components:
        print(f'{column} =\n\t{components[column]["Values"]}')


def functional(functional):
    separator1()
    print(f'Functional:\n\t{functional}')


def __print_block(title, df, print_components=True):
    separator1()
    print(f'{title}:')
    print(df)
    if print_components:
        __print_components(df)


def __split_by_symbols(functional, split_symbols):
    components = {}
    residuum = functional
    for symbol in split_symbols:
        component = residuum.coeff(symbol).simplify()
        residuum = residuum - component * symbol
        # residuum = residuum.simplify()
        residuum = residuum.expand()
        components[symbol] = component
    components[1] = residuum
    return components


def by_components(functional, split_symbols, title):
    functional = functional.expand()
    components = __split_by_symbols(functional, split_symbols)

    df = pd.DataFrame(components, index=[0])
    df.index = ['Values']
    df.columns.name = 'Coefficients'

    __print_block(title, df)


def legendr_condition(condition):
    separator1()
    if isinstance(condition, bool):
        print(f'Legendr condition:\n\t{condition}')
    else:
        print(f"f_d2x = {condition} is not a number evaluate it manually.")


def k_matrix_results(k):
    separator1()
    print('K matrix:\n', k)
    separator2()
    print(f'k11 =\n\t{k[0, 0]}', f'k12 = k21 =\n\t{k[0, 1]}', f'k22 =\n\t{k[1, 1]}', sep='\n')


def convex_range(convex_range):
    separator1()
    print('Convex range:')
    print(f'ta =\n\t{convex_range[0]}\n'
          f'tb =\n\t{convex_range[1]}')


def basis_functions_derivatives(_func_dict):
    separator1()
    print('Basis functions derivatives:')
    for (t1, t2), (dfi1, dfi2) in _func_dict.items():
        separator2()
        print(f'for t in <{t1}, {t2}>:')
        print(f'dfi1 =\n\t{dfi1}\ndfi2 =\n\t{dfi2}')


def basis_functions_second_derivatives(second_derivatives):
    second_derivative_names = [f'd2F(x, fi{j}, fi{i})' for i in range(1, 3) for j in range(1, 3)]
    separator1()
    print('Basis functions second derivatives:')
    for name, df in zip(second_derivative_names, second_derivatives):
        separator2()
        print(f'{name} =\n\t{df}')


def p_q_derivatives(p_q_derivatives):
    p, q = sp.symbols('p q')
    separator1()
    print('Basis functions - derivatives - p, q direction:')
    names = [f'dF(p*fi1 + q*fi2, fi{i})' for i in range(1, 3)]
    for name, df in zip(names, p_q_derivatives):
        by_components(df, [p, q], name)


