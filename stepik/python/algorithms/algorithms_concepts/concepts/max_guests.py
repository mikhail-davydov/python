def max_guests(n: int, m: int) -> int:
    return (n - 1) * m * 3


if __name__ == '__main__':
    print(max_guests(5, 10))
    print(max_guests(10, 10))
    print(max_guests(2, 5))
