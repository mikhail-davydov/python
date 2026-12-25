def binary_search(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        middle = left + (right - left) // 2
        elem = nums[middle]

        if elem == target:
            return middle

        if elem < target:
            left = middle + 1
        else:
            right = middle - 1

    return -1


if __name__ == '__main__':
    print(binary_search([10, 20, 30, 40, 50], 40))
    print(binary_search([10, 20, 30, 40, 50], 60))
    print(binary_search([1, 2, 3, 4, 5], 1))
