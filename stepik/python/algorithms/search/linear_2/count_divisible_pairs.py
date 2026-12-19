def count_divisible_pairs(nums: list[int]) -> int:
    counter = 0
    total = 0
    for num in nums:
        if num % 13 == 0:
            counter += 1
            total += len(nums) - counter

    return total


if __name__ == '__main__':
    print(count_divisible_pairs([26, 9, 4, 13]))  # пары: (26, 9), (26, 4), (26, 13), (9, 13), (4, 13)
    print(count_divisible_pairs([16, 4, 9, 25]))  # подходящих пар нет
    print(count_divisible_pairs([1]))  # подходящих пар нет
    print(count_divisible_pairs([13, 26, 1]))  # пары: (1, 26), (1, 13), (13, 26)


# alt
def count_divisible_pairs(nums):
    n = len(nums)
    count = 0
    for num in nums:
        if num % 13 == 0:
            count += 1
    return count * (count - 1) // 2 + count * (n - count)
