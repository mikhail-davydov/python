from typing import Callable


def polynomial_creator(p: tuple) -> Callable:
    def polynomial_value(n: int) -> int:
        power = len(p) - 1
        value = 0

        for x in p:
            value += x * n ** power
            power -= 1

        return value

    return polynomial_value


if __name__ == '__main__':
    p = polynomial_creator((1, 1, 1))  # P(x) = x^2 + x + 1

    print(p(1))  # P(1) = 1^2 + 1 + 1
    print(p(2))  # P(2) = 2^2 + 2 + 1
    print(p(3))  # P(3) = 3^2 + 3 + 1


# alt

class polynomial_creator:
    def __init__(self, coeffs):
        self._coeffs = coeffs

    def __call__(self, n):
        result = 0
        for coeff in self._coeffs:
            result = result * n + coeff
        return result


# alt

def polynomial_creator(coeffs):
    def polynomial(x):
        res = coeffs[0]
        for i in range(1, len(coeffs)):
            res = res * x + coeffs[i]
        return res

    return polynomial


# alt

from functools import reduce


def polynomial_creator(coeffs: tuple[int, ...]):
    return lambda n: reduce(lambda s, k: s * n + k, coeffs)
