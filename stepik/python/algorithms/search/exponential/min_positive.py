from collections.abc import Callable


def min_positive(func: Callable) -> int:
    right = 1

    while func(right) < 0:
        right *= 2

    left = right // 2

    while left <= right:
        target = left + (right - left) // 2
        result = func(target)

        if result > 0:
            right = target - 1
        else:
            left = target + 1

    return func(left)


if __name__ == '__main__':
    def func(x):
        return x + 1


    print(min_positive(func))  # func(0) = 1


    def func(x):
        return 2 * x ** 5 - 100


    print(min_positive(func))  # func(0) = -100, func(1) = -98, func(2) = -36, func(3) = 386
