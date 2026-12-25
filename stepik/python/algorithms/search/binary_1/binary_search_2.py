def binary_search(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1

    while left <= right:
        middle = left + (right - left) // 2
        elem = nums[middle]

        if elem == target:
            return middle

        if elem > target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


if __name__ == '__main__':
    print(binary_search([50, 40, 30, 20, 10], 30))
    print(binary_search([50, 40, 30, 20, 10], 0))
    print(binary_search([5, 4, 3, 2, 1], 5))
