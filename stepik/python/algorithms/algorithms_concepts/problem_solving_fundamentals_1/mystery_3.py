def mystery(n: int) -> int:
    if n == 1:
        return n
    return int((1 + n) * n / 2)


if __name__ == '__main__':
    print(mystery(1))
    print(mystery(2))
    print(mystery(3))
    print(mystery(4))
    print(mystery(5))
    print(mystery(100))
