def max_of_two(a, b):
    if a < b:
        return b
    return a


def max_of_four(a, b, c, d):
    return max_of_two(max_of_two(a, b), max_of_two(c, d))


if __name__ == '__main__':
    print(max_of_four(4, 9, 10, 5))
    print(max_of_four(5, 5, 5, 5))
    print(max_of_four(0, -1, -1, 0))
