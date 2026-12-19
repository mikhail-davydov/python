# incorrect
# def add_one(digits: list[int]) -> list[int]:
#     digit = int(''.join(map(str, digits))) + 1
#     return list(map(int, str(digit)))

def add_one(digits: list[int]) -> list[int]:
    reminder = 1
    result = []
    for digit in reversed(digits):
        new_digit = digit + reminder
        digit = new_digit % 10
        result.append(digit)
        reminder = 1 if new_digit == 10 else 0
    if reminder:
        result.append(reminder)

    result.reverse()
    return result


if __name__ == '__main__':
    print(add_one([1, 2, 3]))  # число 123
    print(add_one([3, 2, 1]))  # число 321
    print(add_one([9, 9]))  # число 99
    print(add_one([1, 0, 9]))  # число 109
    print(add_one([1, 0, 0, 0]))


# alt
def add_one(digits):
    result = list(digits)
    n = len(result)
    for i in range(n - 1, -1, -1):
        if result[i] == 9:
            result[i] = 0
        else:
            result[i] += 1
            return result
    result.insert(0, 1)
    return result
