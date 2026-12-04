def equation_of_line(values: list[int]):
    b = values[0]
    k = values[1] - values[0]

    for x, y in enumerate(values):
        if y != k * x + b:
            return None

    if k == 0:
        return f'y = {b}'

    if k == 1:
        term = 'x'
    elif k == -1:
        term = '-x'
    else:
        term = f'{k}x'

    if b == 0:
        return f'y = {term}'
    if b > 0:
        return f'y = {term} + {b}'
    return f'y = {term} - {abs(b)}'


if __name__ == '__main__':
    print(equation_of_line([0, 1, 2, 3, 4]))
