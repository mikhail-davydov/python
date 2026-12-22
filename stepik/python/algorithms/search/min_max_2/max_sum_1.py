def max_sum(nums: list[int]) -> int:
    total = -1
    current_total = 0
    negative_found = False

    for num in nums:
        if num < 0:
            if negative_found:
                total = max(total, current_total)
            negative_found = True
            current_total = 0
        else:
            current_total += num

    return total


if __name__ == '__main__':
    print(max_sum([1, -2, -3, 4]))  # сумма между -2 и -3 равна 0
    print(max_sum([1, -2, 3, 4, -5]))  # сумма между -2 и -5 равна 3 + 4 = 7
    print(max_sum([-1, 2, 3, -5, 6, 7, -8]))  # сумма между -1 и -5 равна 5; сумма между -5 и -8 равна 13
