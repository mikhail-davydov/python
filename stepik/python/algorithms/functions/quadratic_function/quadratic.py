def get_str_coef(coef: int, *, is_const: bool = False) -> str:
    if coef == 0:
        return ''
    coef_mod = abs(coef)
    num = '' if (coef_mod == 1 and not is_const) else str(coef_mod)
    sign = ' -' if coef < 0 else ' +'
    return f'{sign} {num}'


def quadratic(x1: int, x2: int) -> str:
    b = -(x1 + x2)
    b_str = get_str_coef(b)
    c = x1 * x2
    c_str = get_str_coef(c, is_const=True)
    return f'x^2{b_str + "x" if b_str else ""}{c_str} = 0'


if __name__ == '__main__':
    print(quadratic(1, 2))
