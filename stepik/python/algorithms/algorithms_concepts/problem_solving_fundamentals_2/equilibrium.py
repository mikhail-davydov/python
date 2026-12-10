def equilibrium(nums: list[int]) -> int:
    zero_sum = 0
    for i, num in enumerate(nums):
        before = sum(nums[:i]) or zero_sum
        after = sum(nums[i + 1:]) or zero_sum
        if before == after:
            return i

    return -1


if __name__ == '__main__':
    print(equilibrium([1, 3, 5, 2, 2]))
    print(equilibrium([1]))
    print(equilibrium([1, 2]))


# alt
def equilibrium(nums):
    total_sum = sum(nums)
    current_sum = 0
    for i in range(len(nums)):
        if current_sum == total_sum - current_sum - nums[i]:
            return i
        current_sum += nums[i]
    return -1


# alt
def equilibrium(nums: list[int]) -> int:
    left, right = 0, sum(nums) - nums[0]
    if left == right:
        return 0
    for i in range(1, len(nums)):
        right -= nums[i]
        left += nums[i - 1]
        if left == right:
            return i
    return -1
