def adjacent_parity(nums: list[int]) -> bool:
    n = len(nums)
    evens_count = odds_count = 0

    for num in nums:
        if num % 2 == 0:
            evens_count += 1
        else:
            odds_count += 1

    if abs(odds_count - evens_count) in (0, 1) or evens_count == n or odds_count == n:
        return True

    return False


if __name__ == '__main__':
    print(adjacent_parity([5, 2, 2, 7, 1]))  # 5, 2, 7, 2, 1
    print(adjacent_parity([1, 3, 2, 5]))
    print(adjacent_parity([1, 1, 1, 1, 1]))  # 1, 1, 1, 1, 1


# alt
def adjacent_parity(nums):
    result = 0
    for num in nums:
        result += 1 if num % 2 else -1
    return abs(result) in (0, 1, len(nums))
