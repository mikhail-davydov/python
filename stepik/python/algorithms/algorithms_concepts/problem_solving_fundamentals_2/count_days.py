def count_days(cur: int) -> int:
    days = 0
    while cur % 2 != 0:
        cur = (cur - 1) // 2
        days += 1
    return days


if __name__ == '__main__':
    print(count_days(2))
    print(count_days(5))
    print(count_days(11))
    print(count_days(23))
    print(count_days(10))
