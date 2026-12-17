def linear_search(nums: list[int], target: int, reverse: bool = False) -> int:
    start = len(nums) - 1 if reverse else 0
    stop = -1 if reverse else len(nums)
    step = -1 if reverse else 1

    for i in range(start, stop, step):
        if nums[i] == target:
            return i

    return -1


if __name__ == '__main__':
    print(linear_search([1, 5, 7], 5))
    print(linear_search([2, 1, 7, 2], 2))
    print(linear_search([12, 4, 1], 9))


# alt
def linear_search(nums, target, reverse=False):
    start, stop, step = (len(nums) - 1, -1, -1) if reverse else (0, len(nums), 1)
    for idx in range(start, stop, step):
        if nums[idx] == target:
            return idx
    return -1


# alt
def linear_search(nums, target, reverse=False):
    if reverse:
        for i in range(len(nums)):
            if nums[~i] == target:
                return len(nums) + (~i)
    else:
        for i in range(len(nums)):
            if nums[i] == target:
                return i

    return -1
