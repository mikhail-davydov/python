def max_difference(nums: list[int]) -> int:
    min_num = nums[0]
    max_diff = -1
    for i in range(1, len(nums)):
        if nums[i] < min_num:
            min_num = nums[i]
        max_diff = max(nums[i] - min_num, max_diff)

    return max_diff or -1


if __name__ == '__main__':
    print(max_difference([8, 2, 6, 5]))  # 6 - 2 = 4; 5 - 2 = 3
    print(max_difference([2, 6, 3, 11]))  # 6 - 2 = 4; 3 - 2 = 1; 11 - 2 = 9; 11 - 6 = 5; 11 - 3 = 8
    print(max_difference([7, 5, 4, 1]))  # в списке нет подходящих пар


# alt
def max_difference(nums):
    min_val = nums[0]
    max_diff = -1
    for num in nums:
        if num <= min_val:
            min_val = num
        else:
            max_diff = max(max_diff, num - min_val)
    return max_diff
