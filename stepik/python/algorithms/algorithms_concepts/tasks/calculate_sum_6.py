def calculate_sum(n: int) -> float:
    return 1 - 1 / n


if __name__ == '__main__':
    print(calculate_sum(2))  # 1/2
    print(calculate_sum(5))  # 1/2 + 1/6 + 1/12 + 1/20
    print(calculate_sum(8))  # 1/2 + 1/6 + 1/12 + 1/20 + 1/30 + 1/42 + 1/56
