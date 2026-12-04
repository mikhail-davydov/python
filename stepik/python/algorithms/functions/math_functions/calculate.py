def calculate(vars: str, values: list[int], exp: str) -> int:
    variables = dict(zip(vars, values))
    total = 0
    sign = 1
    for char in exp:
        if char == '+':
            sign = 1
        elif char == '-':
            sign = -1
        else:
            total += sign * variables[char]
    return total


if __name__ == '__main__':
    print(calculate('xyz', [1, 2, 3], 'x-y+z'))
