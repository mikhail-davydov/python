def find_index_of_max(nums: list[int], reverse: bool = False) -> int:
    range_obj = range(len(nums) - 1, -1, -1) if reverse else range(len(nums))
    max_element = max(nums)
    for i in range_obj:
        if nums[i] == max_element:
            return i
    return -1


if __name__ == '__main__':
    print(find_index_of_max([1, 5, 3, 2, 4]))
    print(find_index_of_max([3, 2, 4, 1, 4]))
    print(find_index_of_max([3, 2, 4, 1, 4], reverse=True))
