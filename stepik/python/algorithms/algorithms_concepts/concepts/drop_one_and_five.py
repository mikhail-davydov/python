def drop_one_and_five(n: int):
    multiplier = 0
    result = 0
    rest = n
    while rest:
        rest, reminder = divmod(rest, 10)
        if reminder not in (1, 5):
            result += 10 ** multiplier * reminder
            multiplier += 1

    return result


if __name__ == '__main__':
    print(drop_one_and_five(527012))
    print(drop_one_and_five(2468))
    print(drop_one_and_five(0))
