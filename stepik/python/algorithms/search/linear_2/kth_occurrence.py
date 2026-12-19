def kth_occurrence(nums: list[int], target: int, k: int) -> int:
    count = 0

    for idx, num in enumerate(nums):
        if num == target:
            count += 1
        if count == k:
            return idx

    return -1


if __name__ == '__main__':
    print(kth_occurrence([1, 2, 3, 1, 2, 3, 1, 2, 3, 1], 3, 3))  # индекс 3-го вхождения числа 3
    print(kth_occurrence([2, 2, 2, 2, 2], 2, 6))  # индекс 6-го вхождения числа 2
    print(kth_occurrence([5], 5, 1))  # индекс 1-го вхождения числа 5
    print(kth_occurrence([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 9, 1))  # индекс 1-го вхождения числа 9
