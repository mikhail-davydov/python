def bounded_binary_search(nums: list[int],
                          target: int,
                          left: int | None = None,
                          right: int | None = None) -> int:
    if left is None:
        left = 0
    if right is None:
        right = len(nums) - 1
    left = max(left, 0)
    right = min(right, len(nums) - 1)

    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]
        if item == target:
            return middle
        if item < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


if __name__ == '__main__':
    print(bounded_binary_search([10, 20, 30, 40, 50], 40))  # 3
    print(bounded_binary_search([10, 20, 30, 40, 50], 60, left=0, right=4))  # -1
    print(bounded_binary_search([-1, 0, 1], -1, right=1))  # 0
    print(bounded_binary_search([1, 3, 5, 7, 9], 5, 0, 1))  # -1
