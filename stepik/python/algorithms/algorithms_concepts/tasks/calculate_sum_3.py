def calculate_sum(n):
    result = n * (n + 1) // 2
    return result ** 2


if __name__ == '__main__':
    print(calculate_sum(1))  # 1
    print(calculate_sum(2))  # 1 + 8
    print(calculate_sum(3))  # 1 + 8 + 27
