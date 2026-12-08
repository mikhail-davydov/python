def training_time(n: int, m: int, s: int, b: int) -> tuple[int, int]:
    total_training_seconds = n * (m * 60 + s) + b * (n - 1)
    return divmod(total_training_seconds, 60)


if __name__ == '__main__':
    print(training_time(3, 2, 10, 90))
    print(training_time(1, 1, 0, 0))
    print(training_time(1, 0, 1, 0))
