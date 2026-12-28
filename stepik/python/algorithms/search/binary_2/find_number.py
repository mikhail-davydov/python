def find_min_idx(nums: list[int]) -> int:
    left, right = 0, len(nums) - 1
    while left < right:
        middle = left + (right - left) // 2
        if nums[middle] > nums[right]:
            left = middle + 1
        else:
            right = middle
    return left


def find_number(nums: list[int], target: int) -> int:
    n = len(nums)
    left = find_min_idx(nums)
    right = left + n

    while left <= right:
        mid = left + (right - left) // 2
        item = nums[mid % n]

        if item == target:
            return mid % n
        elif item < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


if __name__ == "__main__":
    print(find_number([1, 2, 3, 4, 5], 4))
    print(find_number([3, 4, 5, 1, 2], 4))
    print(find_number([5, 1, 2, 3, 4], 10))

    print(find_number([3, 4, 8, -10, -6], 8))


# alt
def find_number(nums: list[int], target: int) -> int:
    shift = find_min_idx(nums)

    if nums[-1] >= target:
        left, right = shift, len(nums) - 1
    else:
        left, right = 0, shift - 1

    while left <= right:
        middle = left + (right - left) // 2
        el = nums[middle]
        if el == target:
            return middle
        if el < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1
