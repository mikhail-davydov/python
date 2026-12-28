def find_min(nums: list[int]) -> int:
    min_item = nums[0]
    left, right = 0, len(nums) - 1

    if nums[left] <= nums[right]:
        return nums[left]

    while left <= right:
        mid = left + (right - left) // 2
        item = nums[mid]

        if item < min_item:
            min_item = item
            right = mid - 1
        else:
            left = mid + 1

    return min_item


if __name__ == "__main__":
    print(find_min([1, 2, 3, 4, 5]))
    print(find_min([6, 8, 10, 2, 4]))
    print(find_min([1, -3, -2, -1, 0]))


# alt
def find_min(nums):
    left, right = 0, len(nums) - 1
    while left < right:
        middle = left + (right - left) // 2
        if nums[middle] > nums[right]:
            left = middle + 1
        else:
            right = middle
    return nums[left]
