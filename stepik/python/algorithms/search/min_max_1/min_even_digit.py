def min_even_digit(num: int) -> int:
    min_value = 9

    while num > 0:
        num, reminder = divmod(num, 10)
        if reminder % 2 == 0:
            min_value = min(reminder, min_value)

    return min_value if min_value < 9 else -1


if __name__ == '__main__':
    print(min_even_digit(1))
    print(min_even_digit(8))
    print(min_even_digit(526))
