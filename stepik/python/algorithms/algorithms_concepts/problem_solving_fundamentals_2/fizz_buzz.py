from typing import Any


def get_value(i: int) -> Any:
    if i % 3 == 0 and i % 5 == 0:
        return 'FizzBuzz'
    if i % 5 == 0:
        return 'Buzz'
    if i % 3 == 0:
        return 'Fizz'
    return i


def fizz_buzz(n: int) -> list[Any]:
    return [get_value(i) for i in range(1, n + 1)]


if __name__ == '__main__':
    print(fizz_buzz(3))
    print(fizz_buzz(5))
    print(fizz_buzz(15))


# alt

def fizz_buzz(n):
    result = []
    for i in range(1, n + 1):
        match (i % 3, i % 5):
            case (0, 0):
                result.append("FizzBuzz")
            case (0, _):
                result.append("Fizz")
            case (_, 0):
                result.append("Buzz")
            case _:
                result.append(i)
    return result
