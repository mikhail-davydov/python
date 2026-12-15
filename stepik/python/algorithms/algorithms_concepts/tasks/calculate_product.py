from decimal import Decimal


def calculate_product(n: int):
    # (1 - 1/2)(1 - 1/3)...(1 - 1/n) = 1/n
    result = Decimal(1) / Decimal(n)
    return format(result, 'f')  # fixed-point, e.g. 0.0000005


if __name__ == '__main__':
    print(calculate_product(2))
    print(calculate_product(4))
    print(calculate_product(5))


# alt

def calculate_product(n):
    return 1 / n
