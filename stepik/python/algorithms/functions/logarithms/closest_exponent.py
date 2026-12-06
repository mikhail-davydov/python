from math import log2, floor, ceil


def closest_exponent(n: int) -> int:
    value = log2(n)
    return int(value) if value.is_integer() else floor(value) + 1


if __name__ == '__main__':
    print(closest_exponent(8))  # 2^3 = 8 >= 8
    print(closest_exponent(7))  # 2^3 = 8 > 7
    print(closest_exponent(9))  # 2^4 = 16 > 9


# alt

def closest_exponent(n: int) -> int:
    return ceil(log2(n))
