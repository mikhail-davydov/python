import math

# correct only for 3 digits
def swap_digits(n: int) -> int:
    digits_count = math.floor(math.log10(n))
    total = 0
    rest = n
    for pow in range(digits_count, -1, -1):
        remainder = rest % 10
        rest = rest // 10
        total += 10 ** pow * remainder

    return total


if __name__ == '__main__':
    print(swap_digits(123))
    print(swap_digits(550))
    print(swap_digits(500))


# alt

# common case
def swap_digits(n):
    k = 10 ** int(math.log10(n))
    return n + (n % 10 - n // k) * (k - 1)
