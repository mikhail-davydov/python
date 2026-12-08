def snake(n: int):
    for i in range(1, n + 1):
        if i % 4 == 0:
            print('*')
        elif i % 2 == 0:
            print(' ' * (n - 1) + '*')
        else:
            print('*' * n)


if __name__ == '__main__':
    snake(1)
    print()
    snake(3)
    print()
    snake(5)
