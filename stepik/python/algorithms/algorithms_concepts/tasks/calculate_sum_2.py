def calculate_sum(n):
    last_value = 1 + (n - 1) * 2
    return n * (last_value + 1) // 2


if __name__ == '__main__':
    print(calculate_sum(1))  # 1
    print(calculate_sum(3))  # 1 + 3 + 5
    print(calculate_sum(5))  # 1 + 3 + 5 + 7 + 9


# alt
def calculate_sum(n):
    return n * n
