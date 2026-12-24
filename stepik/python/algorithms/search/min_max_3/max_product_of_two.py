def max_product_of_two(nums: list[int]) -> float | int:
    max1 = max2 = float('-inf')
    min1 = min2 = float('inf')
    for num in nums:
        if num > max1:
            max1, max2 = num, max1
        elif num > max2:
            max2 = num

        if num < min1:
            min1, min2 = num, min1
        elif num < min2:
            min2 = num

    return max(max1 * max2, min1 * min2)


if __name__ == '__main__':
    print(max_product_of_two([5, 2, 6, 1, 7]))
    print(max_product_of_two([-5, 2, -6, 1, 7]))
    print(max_product_of_two([1, 2]))
