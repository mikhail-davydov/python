def mystery(n: int):
    return n + 2 if n % 2 == 0 else n + 1


if __name__ == '__main__':
    print(mystery(1))
    print(mystery(2))
    print(mystery(3))
    print(mystery(4))
