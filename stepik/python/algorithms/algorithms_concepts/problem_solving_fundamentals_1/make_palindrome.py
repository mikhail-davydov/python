import math


def reverse_num(n: int) -> int:
    multiplier = int(math.log10(n))
    rest = n
    new_n = 0
    while rest > 0:
        rest, reminder = divmod(rest, 10)
        new_n += 10 ** multiplier * reminder
        multiplier -= 1

    return new_n


def is_palindrome(n: int) -> bool:
    return n == reverse_num(n)


def make_palindrome(n: int) -> int:
    if is_palindrome(n):
        return n

    new_num = n + reverse_num(n)
    for _ in range(5):
        if is_palindrome(new_num):
            return new_num
        new_num = new_num + reverse_num(new_num)

    return -1


if __name__ == '__main__':
    print(make_palindrome(101))
    print(make_palindrome(23))
    print(make_palindrome(196))


# alt

def reverse_number(n):
    result = 0
    while n > 0:
        last_digit = n % 10
        result = result * 10 + last_digit
        n //= 10
    return result
