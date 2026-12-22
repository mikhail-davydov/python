def min_max(nums: list[int]) -> tuple[int, int]:
    min_value = float('inf')
    max_value = float('-inf')

    for num in nums:
        if num < min_value:
            min_value = num
        if num > max_value:
            max_value = num

    return int(min_value), int(max_value)


def can_nest(nums1: list[int], nums2: list[int]) -> bool:
    min_value_1, max_value_1 = min_max(nums1)
    min_value_2, max_value_2 = min_max(nums2)

    return (((min_value_1 > min_value_2) and (max_value_1 < max_value_2)) or
            ((min_value_2 > min_value_1) and (max_value_2 < max_value_1)))


if __name__ == '__main__':
    print(can_nest([1, 2, 3, 4], [0, 6]))  # первый список можно вложить во второй
    print(can_nest([4, 0], [3, 1]))  # второй список можно вложить в первый
    print(can_nest([9, 9, 8], [8, 9]))  # минимумы и максимумы списков совпадают


# alt
def can_nest(nums1, nums2):
    min1, max1 = min(nums1), max(nums1)
    min2, max2 = min(nums2), max(nums2)

    return (min1 > min2 and max1 < max2) or (min2 > min1 and max2 < max1)
