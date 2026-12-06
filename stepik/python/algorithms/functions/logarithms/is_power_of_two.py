from math import log2


def is_power_of_two(n: int) -> bool:
    return log2(n).is_integer()


if __name__ == '__main__':
    print(is_power_of_two(16))
    print(is_power_of_two(15))
