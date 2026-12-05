def get_func_value(a, b, c, x) -> tuple[int, int]:
    value = a * x ** 2 + b * x + c
    return x, value


def quadratic_values(a: int,
                     b: int,
                     c: int,
                     start: int = 0,
                     step: int = 1
                     ) -> list[tuple[int, int]]:
    return [get_func_value(a, b, c, start + i * step) for i in range(10)]


if __name__ == '__main__':
    print(quadratic_values(1, 0, 0))
