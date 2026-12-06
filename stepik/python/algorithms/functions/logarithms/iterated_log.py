import math


def iterated_log(n: int | float) -> int:
    if n == 1:
        return 0

    result = math.log2(n)
    iterations = 1
    while True:
        if result <= 1:
            return iterations
        result = math.log2(result)
        iterations += 1


if __name__ == '__main__':
    print(iterated_log(1))  # 1
    print(iterated_log(2))  # log2(2) = 1
    print(iterated_log(3))  # log2(3) = 1.58; log2(1.58) = 0.66
    print(iterated_log(4))  # log2(4) = 2; log2(2) = 1
    print(iterated_log(5))  # log2(5) = 2.32; log2(2.32) = 1.21; log2(1.21) = 0.27


# alt

def iterated_log(num):
    count = 0

    while num > 1:
        num = math.log2(num)
        count += 1

    return count


# alt

def iterated_log(num):
    if num <= 1:
        return 0
    return 1 + iterated_log(math.log2(num))
