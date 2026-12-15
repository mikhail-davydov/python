def sold_out(n: int, m: int) -> int:
    if n > m:
        return 1

    return 2 * (m - n) + 2


if __name__ == '__main__':
    print(sold_out(10, 5))
    print(sold_out(10, 10))
    print(sold_out(5, 10))
