def count_occurrences(nums: list[int], target: int, start: int, end: int) -> int:
    if start >= end:
        return 0

    count = 0
    end = min(end, len(nums))
    for i in range(start, end):
        if nums[i] == target:
            count += 1

    return count


if __name__ == '__main__':
    print(count_occurrences([1, 3, 2, 1, 5, 4, 1, 6], 1, 2, 5))  # число 1 в подсписке [2, 1, 5]
    print(count_occurrences([1, 3, 2, 1, 5, 4, 1, 6], 1, 2, 7))  # число 1 в подсписке [2, 1, 5, 4, 1]
    print(count_occurrences([7, 2, 7, 1], 7, 0, 4))  # число 7 в подсписке [7, 2, 7, 1]


# alt
def count_occurrences(nums, target, start, end):
    return sum(1 for i in range(start, end) if nums[i] == target)
