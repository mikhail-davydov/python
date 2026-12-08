def is_power_of_four(n):
    if n < 1 or n & (n - 1):
        return False

    return (n.bit_length() - 1) % 2 == 0


if __name__ == '__main__':
    print(is_power_of_four(16))
