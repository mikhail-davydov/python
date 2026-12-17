def digits_sum(n: int) -> int:
    total = 0
    while n > 0:
        total += n % 10
        n //= 10

    return total


def count_numbers(n: int, k: int) -> int:
    total = 0
    for num in range(1, n + 1):
        if num < 10 and 0 >= k:
            total += 1
        if num >= 10:
            total = total + 1 if num - digits_sum(num) >= k else total

    return total


if __name__ == '__main__':
    print(count_numbers(13, 2))  # 10, 11, 12, 13
    print(count_numbers(10, 5))  # 10
    print(count_numbers(1, 0))  # 1
    print(count_numbers(10, 0))  # 1, 2, 3, 4, 5, 6, 7, 8, 9, 10


# alt
def count_numbers(n: int, k: int) -> int:
    count = 0
    for i in range(1, n + 1):
        if i - digits_sum(i) >= k:
            count += 1
    return count
