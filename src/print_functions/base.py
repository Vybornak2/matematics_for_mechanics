
def separator1():
    print(100 * '=')


def separator2():
    print(100 * '-')


def print_dict(title, _dict):
    separator1()
    print(title, ':')
    separator2()
    for key, value in _dict.items():
        print(f'{key} =\n\t{value}')
