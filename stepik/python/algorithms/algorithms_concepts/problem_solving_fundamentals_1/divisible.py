def divisible(n: int) -> int:
    count = 0
    rest = n
    while rest > 0:
        rest, reminder = divmod(rest, 10)
        if reminder and n % reminder == 0:
            count += 1

    return count


if __name__ == '__main__':
    print(divisible(22))
    print(divisible(500))
    print(divisible(1))
    print(divisible(2340))
    print(divisible(23))
