def find_index(nums: list[int], target: int) -> int:
    right = 1

    while nums[right] <= target:
        right *= 2

    left = right // 2

    while left <= right:
        mid = left + (right - left) // 2
        item = nums[mid]

        if item == target:
            return mid
        if item < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


if __name__ == '__main__':
    pass
    # print(find_index(nums1, 13))  # nums1 = [4, 7, 10, 13, 16, ...]
    # print(find_index(nums1, 11))  # nums1 = [4, 7, 10, 13, 16, ...]
    # print(find_index(nums1, 4))  # nums1 = [4, 7, 10, 13, 16, ...]
