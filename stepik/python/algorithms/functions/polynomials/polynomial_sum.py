def polynomial_sum(p1: tuple, p2: tuple) -> tuple:
    p1_lst = list(p1)[::-1]
    p2_lst = list(p2)[::-1]

    while len(p2_lst) < len(p1_lst):
        p2_lst.append(0)

    while len(p1_lst) < len(p2_lst):
        p1_lst.append(0)

    coef_lst = [sum(x) for x in zip(p1_lst, p2_lst)]

    while coef_lst and coef_lst[-1] == 0:
        coef_lst.pop()

    return tuple(coef_lst[::-1])


if __name__ == '__main__':
    p1 = (2, -4, 5)
    # P1(x) = 2x^2 - 4x + 5

    p2 = (3, 2)
    # P2(x) = 3x + 2

    print(polynomial_sum(p1, p2))
    # P1(x) + P2(x) = 2x^2 - x + 7


# alt

def polynomial_sum(p1, p2):
    m = max(len(p1), len(p2))
    p1 = [0] * (m - len(p1)) + list(p1)
    p2 = [0] * (m - len(p2)) + list(p2)
    p = [a + b for a, b in zip(p1, p2)]
    while p[0] == 0:
        p.pop(0)
    return tuple(p)


# alt

def polynomial_sum(coeffs1, coeffs2):
    c1 = reversed(coeffs1)
    c2 = reversed(coeffs2)
    result = tuple(sum(c) for c in zip_longest(c1, c2, fillvalue=0))[::-1]

    i = 0
    while result and result[i] == 0:
        i += 1

    return result[i:]


# alt

from itertools import zip_longest, dropwhile


def polynomial_sum(coeffs1, coeffs2):
    c1 = reversed(coeffs1)
    c2 = reversed(coeffs2)
    result = tuple(sum(c) for c in zip_longest(c1, c2, fillvalue=0))

    return tuple(dropwhile(lambda c: c == 0, result[::-1]))
