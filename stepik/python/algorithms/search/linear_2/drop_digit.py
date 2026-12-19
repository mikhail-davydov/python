def drop_digit(digits: str) -> str:
    minimum = digits[-1]
    for i in range(1, len(digits)):
        if digits[i] > digits[i - 1]:
            minimum = digits[i - 1]
            break
    digits = digits.replace(minimum, '', 1)
    return digits


if __name__ == '__main__':
    print(drop_digit('27'))
    print(drop_digit('123'))
    print(drop_digit('9614'))


# alt
def drop_digit(digits: str) -> str:
    n = len(digits)
    for i in range(n - 1):
        if digits[i] < digits[i + 1]:
            return digits[:i] + digits[i + 1:]
    return digits[:-1]
