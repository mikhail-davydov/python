def calculate_sum(n: int) -> int:
    if n % 2 == 0:
        return -(n * (n + 1) // 2)
    return -((n - 1) * ((n - 1) + 1) // 2) + n ** 2


if __name__ == '__main__':
    print(calculate_sum(1))  # 1
    print(calculate_sum(4))  # 1 - 4 + 9 - 16
    print(calculate_sum(5))  # 1 - 4 + 9 - 16 + 25
