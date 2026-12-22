def max_digit(num):
    result = float('-inf')
    while num > 0:
        digit = num % 10
        if digit > result:
            result = digit
        num //= 10
    return result


if __name__ == '__main__':
    print(max_digit(1))
    print(max_digit(3))
    print(max_digit(72))
