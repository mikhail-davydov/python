def calculate_sum(n):
    n = n * n
    return n * (n + 1) // 2


if __name__ == '__main__':
    print(calculate_sum(1))  # 1
    print(calculate_sum(3))  # 1 + 2 + 3 + ... + 9
    print(calculate_sum(5))  # 1 + 2 + 3 + ... + 25
