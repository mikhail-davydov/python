def search_insert_position(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]

        if item < target:
            left = middle + 1
        elif item > target:
            right = middle - 1
        else:
            return middle

    return left


if __name__ == "__main__":
    print(search_insert_position([1, 2, 3, 5, 6], 4))  # 3
    print(search_insert_position([1, 2, 3, 5, 6], 0))  # 0
    print(search_insert_position([1, 2, 3, 5, 6], 3))  # 2
