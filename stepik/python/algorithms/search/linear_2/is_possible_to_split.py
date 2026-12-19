def is_possible_to_split(nums: list[int]) -> bool:
    counter = {}
    for num in nums:
        counter[num] = counter.get(num, 0) + 1
        if len(counter) > 2:
            return False

    if len(counter) == 1 or counter.popitem()[1] == counter.popitem()[1]:
        return True

    return False


if __name__ == '__main__':
    print(is_possible_to_split([3, 3, 3, 3]))  # можно разбить на пары (3, 3), (3, 3)
    print(is_possible_to_split([3, 2, 2, 3]))  # можно разбить на пары (2, 3), (2, 3)
    print(is_possible_to_split([1, 2, 3, 4]))  # на пары разбить нельзя


# alt
def is_possible_to_split(nums):
    nums_set = set()
    for num in nums:
        nums_set.add(num)
        if len(nums_set) > 2:
            return False
    return True


# alt
def is_possible_to_split(nums):
    return len(set(nums)) < 3
