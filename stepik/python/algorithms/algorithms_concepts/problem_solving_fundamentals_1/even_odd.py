def even_odd(nums: list[int]) -> bool:
    odd = False
    even = False

    for num in nums:
        if num % 2 == 0:
            even = True
        else:
            odd = True

        if even and odd:
            return False

    return even or odd


if __name__ == '__main__':
    print(even_odd([1, 3, 5, 7]))
    print(even_odd([-2, 4, -6, 8]))
    print(even_odd([1, 3, 4]))


# alt

def even_odd(nums):
    pattern = nums[0] % 2

    for num in nums:
        if num % 2 != pattern:
            return False

    return True
