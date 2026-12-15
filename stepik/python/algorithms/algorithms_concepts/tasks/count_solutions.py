def count_solutions(n):
    counter = 0
    for x in range(1, n + 1):
        for y in range(1, n + 1):
            if n - 3 * x - 2 * y > 0:
                counter += 1
    return counter


if __name__ == '__main__':
    print(count_solutions(5))    # 3x + 2y + z = 5
    print(count_solutions(10))   # 3x + 2y + z = 10
    print(count_solutions(20))   # 3x + 2y + z = 20
