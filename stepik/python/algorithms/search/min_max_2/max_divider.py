def max_divider(nums: list[int]) -> int:
    min_num = min(nums)
    return min_num if all(num % min_num == 0 for num in nums) else -1


if __name__ == '__main__':
    print(max_divider([8, 16, 20, 4, 12]))
    print(max_divider([3, 5, 7, 9, 11]))
    print(max_divider([1, 2, 3, 4, 5]))


# alt
def max_divider(nums):
    min_value = min(nums)
    for num in nums:
        if num % min_value != 0:
            return -1
    return min_value
