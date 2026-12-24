def third_max_value(nums: list[int]) -> float | int:
    first_max = second_max = third_max = float("-inf")
    for num in nums:
        if num > first_max:
            first_max, second_max, third_max = num, first_max, second_max
        elif num > second_max:
            second_max, third_max = num, second_max
        elif num > third_max:
            third_max = num

    return third_max


if __name__ == '__main__':
    print(third_max_value([4, 8, 6, 10]))
    print(third_max_value([4, 4, 4, 4]))
    print(third_max_value([1, 2, 3]))
