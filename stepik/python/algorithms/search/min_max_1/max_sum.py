def max_sum(nums: list[int]) -> int | float:
    total = sum(
        num
        for num in nums
        if num > 0
    )

    return total or max(nums)


if __name__ == '__main__':
    print(max_sum([1, 2, -4, -2, 3]))  # 1 + 2 + 3
    print(max_sum([5, 5, 5]))  # 5 + 5 + 5
    print(max_sum([-4, -2, -1]))  # -1
