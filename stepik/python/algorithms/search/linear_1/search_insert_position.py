def search_insert_position(nums: list[int], target: int) -> int:
    for i, num in enumerate(nums):
        if num >= target:
            return i

    return len(nums)


if __name__ == '__main__':
    print(search_insert_position([1, 2, 3, 4, 5], 5))
    print(search_insert_position([1, 2, 3, 4, 5], 6))
    print(search_insert_position([1, 2, 4, 5], 3))
