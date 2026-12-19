def find_sum_indexes(nums: list[int], value: int) -> tuple[int, int] | int:
    start = 0
    total = 0
    for end, num in enumerate(nums):
        total += num
        while start <= end and total > value:
            total -= nums[start]
            start += 1
        if total == value:
            return start, end

    return -1


if __name__ == '__main__':
    print(find_sum_indexes([1, 2, 3, 4, 5, 6], 10))  # подсписок [1, 2, 3, 4]
    print(find_sum_indexes([1, 5, 1, 2, 4, 7, 6], 7))  # подсписок [1, 5, 1]
    print(find_sum_indexes([8, 7, 3, 4, 5, 33, 14], 7))  # подсписок [7]
    print(find_sum_indexes([1], 2))  # подходящего подсписка нет
    print(find_sum_indexes([1, 1, 2, 3], 3))


# alt
def find_sum_indexes(nums, value):
    n = len(nums)

    for start in range(n):
        current_sum = 0

        for end in range(start, n):
            current_sum += nums[end]
            if current_sum == value:
                return (start, end)
            if current_sum > value:
                break
    return -1
