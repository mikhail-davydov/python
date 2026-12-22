def find_not_min_max(nums: list[int]) -> int | None:
    max_value = float("-inf")
    min_value = float("inf")

    for num in nums:
        if num > max_value:
            max_value = num
        if num < min_value:
            min_value = num

    for num in nums:
        if num != max_value and num != min_value:
            return num

    return None


if __name__ == '__main__':
    print(find_not_min_max([1, 2, 3]))
    print(find_not_min_max([2, 3, 4, 1, 5]))
    print(find_not_min_max([5, 4, 3, 2, 1]))
