import math


def mystery(n: int) -> int:
    if n == 0:
        return 1

    digits_count = int(math.log10(n) + 1)
    total = 0

    while digits_count > 0:
        n, remainder = divmod(n, 10)
        if remainder in (0, 6, 9):
            total += 1
        if remainder == 8:
            total += 2
        digits_count -= 1

    return total


if __name__ == '__main__':
    print(mystery(0))
    print(mystery(1))
    print(mystery(10))
    print(mystery(8888))


# alt

def mystery(n):
    holes = {0: 1, 6: 1, 9: 1, 8: 2}
    result = 0 if n != 0 else 1

    while n != 0:
        result += holes.get(n % 10, 0)
        n //= 10

    return result
