def nine_divisors(n: int) -> int:
    count = 0
    for num in range(1, n + 1):

        delimiter_count = 2
        for delimiter in range(2, num // 2 + 1):
            if num % delimiter == 0:
                delimiter_count += 1

        if delimiter_count == 9:
            count += 1

    return count


if __name__ == '__main__':
    print(nine_divisors(100))  # 36, 100
    print(nine_divisors(10))
    print(nine_divisors(50))  # 36
    print(nine_divisors(300))  # 36, 100, 196, 225, 256


# alt
def has_nine_divisors(number):
    count = 1
    for n in range(1, number // 2 + 1):
        if number % n == 0:
            count += 1
    return count == 9


def nine_divisors(n):
    count = 0
    for num in range(1, n + 1):
        if has_nine_divisors(num):
            count += 1
    return count
