def max_to_min(nums: list[int]):
    max_value = max(nums)
    min_value = min(nums)

    for i in range(len(nums)):
        if nums[i] == max_value:
            nums[i] = min_value

    # return nums


if __name__ == '__main__':
    data = [1, 3, 3, 3, 4]
    max_to_min(data)
    print(data)

    data = [5, 4, 2, -2, 4, 2, 2, 5]
    max_to_min(data)
    print(data)

    data = [1]
    max_to_min(data)
    print(data)
