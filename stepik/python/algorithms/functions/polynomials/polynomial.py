def polynomial(p: tuple[int, ...]) -> str:
    terms = []

    for power, coefficient in zip(range(len(p) - 1, -1, -1), p):
        if coefficient == 0:
            continue

        if power == 0:
            term = str(abs(coefficient))
        else:
            variable = 'x' if power == 1 else f'x^{power}'
            term = variable if abs(coefficient) == 1 else f'{abs(coefficient)}{variable}'

        if not terms:
            terms.append('-' + term if coefficient < 0 else term)
        else:
            terms.append(('-' if coefficient < 0 else '+') + term)

    return ''.join(terms)


if __name__ == '__main__':
    print(polynomial((1, 3, -1, 1, -2)))