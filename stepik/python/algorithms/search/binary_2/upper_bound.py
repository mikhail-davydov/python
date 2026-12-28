def upper_bound(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    max_idx = -1

    if nums[-1] == target:
        return right

    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]

        if item < target:
            left = middle + 1
        elif item > target:
            right = middle - 1
        else:
            max_idx = middle
            left = middle + 1

    return max_idx


if __name__ == "__main__":
    print(upper_bound([1, 1, 2, 4, 4, 4, 5, 5], 0))
    print(upper_bound([1], 1))
    print(upper_bound([1, 1, 2, 2, 4, 4, 5, 5], 2))


# alt
def upper_bound(nums, target):
    left, right = 0, len(nums) - 1
    result = len(nums)

    while left <= right:
        middle = (left + right) // 2
        if nums[middle] > target:
            right = middle - 1
            result = middle
        else:
            left = middle + 1

    return result
