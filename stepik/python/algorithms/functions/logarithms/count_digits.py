import math


def count_digits(n: int) -> int:
    return math.floor(math.log10(n)) + 1


if __name__ == '__main__':
    print(count_digits(12345))
