def diff_even_odd(a: int, b: int) -> int:
    even_first = a if a % 2 == 0 else a + 1
    even_last = b if b % 2 == 0 else b - 1
    odd_first = a if a % 2 != 0 else a + 1
    odd_last = b if b % 2 != 0 else b - 1

    even_sum = 0
    if even_first <= even_last:
        even_count = (even_last - even_first) // 2 + 1
        even_sum = (even_first + even_last) * even_count // 2

    odd_sum = 0
    if odd_first <= odd_last:
        odd_count = (odd_last - odd_first) // 2 + 1
        odd_sum = (odd_first + odd_last) * odd_count // 2

    return even_sum - odd_sum


if __name__ == '__main__':
    print(diff_even_odd(1, 10))  # (2 + 4 + 6 + 8 + 10) - (1 + 3 + 5 + 7 + 9)
    print(diff_even_odd(3, 8))  # (4 + 6 + 8) - (3 + 5 + 7)
    print(diff_even_odd(1, 1))  # 0 - 1


# alt
def diff_even_odd(a, b):
    a_even = a + a % 2
    b_even = b - b % 2
    even_sum = (b_even + a_even) // 2 * ((b_even - a_even) // 2 + 1)

    a_odd = a + (1 - a % 2)
    b_odd = b - (1 - b % 2)
    odd_sum = (b_odd + a_odd) // 2 * ((b_odd - a_odd) // 2 + 1)

    return even_sum - odd_sum


# alt
def diff_even_odd(a, b):
    parity = a % 2
    if b % 2 == parity:
        return (a + b) // 2 * (-1) ** parity
    return (b - a + 1) // 2 * (-1) ** (not parity)


# alt
def diff_even_odd(a: int, b: int) -> int:
    first_even = a - a % 2
    last_even = b - b % 2
    diff = (last_even - first_even) // 2
    diff += a * (a % 2 == 0)
    diff -= b * (b % 2)
    return diff
