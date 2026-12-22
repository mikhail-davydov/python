def min_max_diff(nums: list[int]) -> int:
    mn = float('inf')
    mx = float('-inf')

    for num in nums:
        if num < mn:
            mn = num
        if num > mx:
            mx = num

    return int(mx - mn)


if __name__ == '__main__':
    print(min_max_diff([4, 5, 3, 2, 1]))  # 5 - 1 = 4
    print(min_max_diff([5, 5, 5, 5, 5]))  # 5 - 5 = 0
    print(min_max_diff([1, 2]))  # 2 - 1 = 1
