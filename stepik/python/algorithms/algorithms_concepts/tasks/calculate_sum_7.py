def calculate_sum(n: int) -> int:
    return n * (n + 1) // 2


if __name__ == '__main__':
    print(calculate_sum(1))  # 1
    print(calculate_sum(2))  # 4 - 1
    print(calculate_sum(3))  # 9 - 4 + 1
