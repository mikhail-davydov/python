def equal(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    min_item = len(nums)
    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]

        if item < middle:
            left = middle + 1
        elif item > middle:
            right = middle - 1
        else:
            min_item = min(min_item, middle)
            right = middle - 1

    return min_item if min_item != len(nums) else -1


if __name__ == "__main__":
    print(equal([-4, -2, 2, 4, 6]))
    print(equal([-1, 0, 1, 2, 3, 4]))
    print(equal([0]))


# alt
def equal(nums):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if mid <= nums[mid]:
            right = mid - 1
        else:
            left = mid + 1

    if len(nums) > left == nums[left]:
        return left
    return -1


# alt
def equal(nums):
    left, right = 0, len(nums) - 1
    min_index = -1
    while left <= right:
        middle = left + (right - left) // 2
        if nums[middle] == middle:
            min_index = middle
            right = middle - 1
        elif nums[middle] < middle:
            left = middle + 1
        else:
            right = middle - 1
    return min_index
