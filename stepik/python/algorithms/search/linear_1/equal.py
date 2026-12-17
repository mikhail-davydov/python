def equal(nums: list[int]) -> int:
    for i, num in enumerate(nums):
        if num == i:
            return num
    return -1


if __name__ == '__main__':
    print(equal([10, 7, 2]))
    print(equal([2, 1, 4, 3]))
    print(equal([2, 9, 4, 8]))
