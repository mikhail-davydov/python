from collections.abc import Callable


def get_argument(func: Callable, value: int) -> int | None:
    right = 1
    left = -1
    while func(right) <= value:
        right *= 2
    while func(left) >= value:
        left *= 2

    while left <= right:
        target = left + (right - left) // 2
        result = func(target)

        if result == value:
            return target
        if result < value:
            left = target + 1
        else:
            right = target - 1

    return None


if __name__ == '__main__':
    def func(x):
        return x + 1


    print(get_argument(func, 1))  # f(0) = 1


    def func(x):
        return 2 * x - 9


    print(get_argument(func, 100))


    def func(x):
        return x ** 3 + 1


    print(get_argument(func, 28))  # f(3) = 28
