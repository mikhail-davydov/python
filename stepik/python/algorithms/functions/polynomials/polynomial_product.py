def polynomial_product(p1: tuple[int, ...], p2: tuple[int, ...]) -> tuple[int, ...]:
    common_len = len(p1) + len(p2) - 1
    matrix = []

    i = 0
    for x in p1:
        coef_lst = [x * y for y in p2]
        matrix.append([0] * i + coef_lst + [0] * (common_len - len(coef_lst) - i))
        i += 1

    return tuple(sum(elements) for elements in zip(*matrix))


if __name__ == '__main__':
    p1 = (2, -4, 5)  # P1(x) = 2x^2 - 4x + 5
    p2 = (3, 2)  # P2(x) = 3x + 2

    print(polynomial_product(p1, p2))  # P1(x) * P2(x) = 6x^3 - 8x^2 + 7x + 10


# alt

def polynomial_product(coeffs1, coeffs2):
    result = [0] * (len(coeffs1) + len(coeffs2) - 1)

    for i in range(len(coeffs1)):
        for j in range(len(coeffs2)):
            result[i + j] += coeffs1[i] * coeffs2[j]

    return tuple(result)
