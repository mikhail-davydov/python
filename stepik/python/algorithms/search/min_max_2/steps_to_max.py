def steps_to_max(nums: list[int]) -> int:
    steps = 0
    max_num = max(nums)

    for num in nums:
        steps += max_num - num

    return steps


if __name__ == '__main__':
    print(steps_to_max([2, 3, 4]))  # 2 -> 3 -> 4; 3 -> 4
    print(steps_to_max([3, 2, 3]))  # 2 -> 3
    print(steps_to_max([3, 3, 3]))


# alt
def steps_to_max(nums):
    max_value = nums[0]
    nums_checked = 0
    steps = 0
    for num in nums:
        diff = abs(num - max_value)
        if num > max_value:
            max_value = num
            steps += diff * nums_checked
        else:
            steps += diff
        nums_checked += 1
    return steps


# alt
def steps_to_max(nums: list[int]) -> int:
    width, height = len(nums), max(nums)
    return width * height - sum(nums)
