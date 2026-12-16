def fizz_buzz(n: int) -> tuple[int, int, int]:
    n = n - 1
    last_3 = n - n % 3
    last_5 = n - n % 5
    last_15 = n - n % 15

    count_15 = (last_15 - 15) // 15 + 1
    count_5 = (last_5 - 5) // 5 + 1 - count_15
    count_3 = (last_3 - 3) // 3 + 1 - count_15

    return count_3, count_5, count_15


if __name__ == '__main__':
    print(fizz_buzz(20))
    print(fizz_buzz(5))
    print(fizz_buzz(6))


# alt
def fizz_buzz(n):
    a = (n - 1) // 3 - (n - 1) // 15
    b = (n - 1) // 5 - (n - 1) // 15
    c = (n - 1) // 15
    return a, b, c
