def ternary_search(nums: list[int], target: int) -> bool:
    left, right = 0, len(nums) - 1
    while left <= right:
        block_size = (right - left) // 3
        left_middle = left + block_size
        right_middle = right - block_size

        if nums[left_middle] == target or nums[right_middle] == target:
            return True

        if target < nums[left_middle]:
            right = left_middle - 1
        elif target > nums[right_middle]:
            left = right_middle + 1
        else:
            left = left_middle + 1
            right = right_middle - 1

    return False


if __name__ == '__main__':
    print(ternary_search([1, 2, 3, 4, 5, 6, 7, 8], 6))
    print(ternary_search([1, 2, 3, 4, 5, 6, 7, 8], 10))
