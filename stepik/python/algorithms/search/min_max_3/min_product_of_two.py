def min_product_of_two(nums: list[int]) -> float | int:
    first_min, second_min = float("inf"), float("inf")
    for num in nums:
        if num < first_min:
            first_min, second_min = num, first_min
        elif num < second_min:
            second_min = num

    return first_min * second_min


if __name__ == '__main__':
    print(min_product_of_two([5, 2, 6, 1, 7]))
    print(min_product_of_two([1, 1, 1, 1, 1]))
    print(min_product_of_two([5, 4, 3, 2, 1]))
