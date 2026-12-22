def max_ascending_sum(nums: list[int]) -> int:
    max_sum = curr_sum = nums[0]
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            curr_sum += nums[i]
        else:
            max_sum = max(curr_sum, max_sum)
            curr_sum = nums[i]

    return max(curr_sum, max_sum)


if __name__ == '__main__':
    print(max_ascending_sum([1, 2, 3, 5, 1, 5]))  # 1 + 2 + 3 + 5 = 11; 1 + 5 = 6
    print(max_ascending_sum([1, 2, 3, 4, 5]))  # 1 + 2 + 3 + 4 + 5 = 15
    print(max_ascending_sum([10, 15, 12, 11, 8, 9, 10]))  # 10 + 15 = 25; 12; 11; 8 + 9 + 10 = 27
