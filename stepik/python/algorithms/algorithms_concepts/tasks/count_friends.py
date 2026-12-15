def count_friends(k: int) -> int:
    return int((1 + (1 + 8 * k) ** 0.5)) // 2


if __name__ == '__main__':
    print(count_friends(1))
    print(count_friends(3))
    print(count_friends(6))
    print(count_friends(10))
