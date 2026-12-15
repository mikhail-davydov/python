def calculate_sum(n: int) -> int:
    return (1 << (n + 1)) - 1


if __name__ == '__main__':
    print(calculate_sum(0))  # 1
    print(calculate_sum(1))  # 1 + 2
    print(calculate_sum(3))  # 1 + 2 + 4 + 8


# alt

def calculate_sum(n):
    return 2 ** (n + 1) - 1
