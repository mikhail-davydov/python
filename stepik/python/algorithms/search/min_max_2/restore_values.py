def restore_values(nums: list[int]) -> list[int]:
    min_value = min(nums) // 2
    result = []
    for num in nums:
        result.append(num - min_value)

    return result


if __name__ == '__main__':
    print(restore_values([5, 9, 4, 7, 8]))
    print(restore_values([2, 3, 4, 5, 6, 7, 8, 9, 10]))
    print(restore_values([6, 10]))


# alt
def restore_values(nums):
    min_value = min(nums) // 2
    return [num - min_value for num in nums]
