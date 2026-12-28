def get_closest_element(nums: list[int], target: int) -> int:
    left, right = 0, len(nums) - 1
    while left <= right:
        middle = left + (right - left) // 2
        item = nums[middle]

        if item == target:
            return item

        if item < target:
            left = middle + 1
        else:
            right = middle - 1

    # После поиска nums[right] < target < nums[left] (если такие индексы существуют).
    if right < 0:
        return nums[0]
    if left >= len(nums):
        return nums[-1]

    lower, upper = nums[right], nums[left]
    # При равной удалённости нужно вернуть наибольшее из чисел.
    return lower if target - lower < upper - target else upper


if __name__ == '__main__':
    print(get_closest_element([1, 2, 3, 5], 4))  # 5
    print(get_closest_element([1, 2, 3, 4, 5], 4))  # 4
    print(get_closest_element([1, 2, 3, 4, 4], 5))  # 4
    print(get_closest_element([1, 1, 2, 2, 4, 4], 3))  # 4
