def sum_of_squares(n: int) -> int:
    total = 0

    for i in range(1, n + 1):
        total += i ** 2

    return total


if __name__ == '__main__':
    print(sum_of_squares(1))  # 1
    print(sum_of_squares(2))  # 1 + 4 = 5
    print(sum_of_squares(3))  # 1 + 4 + 9 = 14


# alt, https://habr.com/ru/articles/823662/
def sum_of_squares(n: int) -> int:
    return n * (n + 1) * (2 * n + 1) // 6


# alt
def sum_of_squares(n):
    return sum(i * i for i in range(1, n + 1))

# alt, RecursionError: maximum recursion depth exceeded
#
# def sum_of_squares(n: int) -> int:
#     if n == 1:
#         return n
#     return n ** 2 + sum_of_squares(n - 1)
