def min_digit_sum(a: int, b: int) -> int:
    if a == b:
        return 1

    total_count = 0
    for i in range(1, 10):
        while i <= b:
            if a <= i <= b:
                total_count += 1
            i *= 10
        if total_count > 0:
            return total_count

    data = {}
    for i in range(a, b + 1):
        rest, reminder = divmod(i, 10)
        digits_sum = reminder
        while rest > 0:
            rest, reminder = divmod(rest, 10)
            digits_sum += reminder
        data[digits_sum] = data.get(digits_sum, 0) + 1

    return data[min(data)]


if __name__ == '__main__':
    print(min_digit_sum(1, 50))
    print(min_digit_sum(1, 100))
    print(min_digit_sum(50, 200))
    print(min_digit_sum(1, 1))
    print(min_digit_sum(1, 1000))
    print(min_digit_sum(456, 678))
    print(min_digit_sum(245, 299))  # 1
    print(min_digit_sum(241, 299))  # 2
