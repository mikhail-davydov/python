def elements_in_the_range(nums: list[int], start: int, end: int) -> bool:
    range_count = end - start + 1
    count = 0
    used = set()
    for num in nums:
        if start <= num <= end and num not in used:
            count += 1
            used.add(num)

    return count == range_count


if __name__ == '__main__':
    print(elements_in_the_range([1, 5, 6, 2, 3, 8, 9, 4], 1, 5))  # список содержит все числа от 1 до 5
    print(elements_in_the_range([1, 3, 5, 2, 7, 8, 4], 2, 6))  # список не содержит число 6
    print(elements_in_the_range([1, 1, 1, 1, 1, 1], 1, 1))  # список содержит все числа от 1 до 1


# alt
def elements_in_the_range(nums, start, end):
    nums = set(nums)
    for num in range(start, end + 1):
        if num not in nums:
            return False
    return True


# alt
def elements_in_the_range(nums, start, end):
    return set(range(start, end + 1)).issubset(nums)
