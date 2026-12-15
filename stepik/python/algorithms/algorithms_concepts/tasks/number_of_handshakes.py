def number_of_handshakes(n: int) -> int:
    return n * (n - 1) // 2


if __name__ == '__main__':
    print(number_of_handshakes(1))
    print(number_of_handshakes(2))
    print(number_of_handshakes(3))
    print(number_of_handshakes(4))
