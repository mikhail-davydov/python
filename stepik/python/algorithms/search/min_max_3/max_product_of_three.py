def max_product_of_three(nums: list[int]) -> int | float:
    largest_1 = largest_2 = largest_3 = float('-inf')
    smallest_1 = smallest_2 = float('inf')

    for num in nums:
        if num >= largest_1:
            largest_3 = largest_2
            largest_2 = largest_1
            largest_1 = num
        elif num >= largest_2:
            largest_3 = largest_2
            largest_2 = num
        elif num > largest_3:
            largest_3 = num

        if num <= smallest_1:
            smallest_2 = smallest_1
            smallest_1 = num
        elif num < smallest_2:
            smallest_2 = num

    return max(
        largest_1 * largest_2 * largest_3,
        smallest_1 * smallest_2 * largest_1,
    )


if __name__ == '__main__':
    print(max_product_of_three([5, 2, 6, 1, 7]))
    print(max_product_of_three([1, 2, 3]))
    print(max_product_of_three([-5, -2, 4, 2, 4]))
