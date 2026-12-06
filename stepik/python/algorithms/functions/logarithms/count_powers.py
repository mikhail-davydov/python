import math


def count_powers(num: int):
    count = math.ceil(math.log10(num))

    n = 0
    total = 0
    to_check = 2
    while total < count:
        total += math.ceil(math.log10(to_check))
        n += 1
        to_check *= 2

    return n


if __name__ == '__main__':
    print(count_powers(248))
    print(count_powers(24816))
    print(count_powers(2))
    print(count_powers(24))
    print(count_powers(248163264128))


# alt

def number_of_powers(powers):
    length = int(math.log10(powers)) + 1
    n = 0
    lg2 = math.log10(2)
    while length != 0:
        n += 1
        length -= int(n * lg2) + 1
    return n
