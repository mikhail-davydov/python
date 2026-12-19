def find_majority_element(nums: list[int]) -> int:
    majority = nums[0]
    counter = 0
    for i in range(len(nums)):
        if nums[i] == majority:
            counter += 1
        else:
            counter -= 1

        if counter == 0:
            majority = nums[i]
            counter = 1

    counter = 0
    for num in nums:
        if num == majority:
            counter += 1

    return majority if counter > len(nums) // 2 else -1


if __name__ == '__main__':
    print(find_majority_element([1, 1, 1, 2, 2]))
    print(find_majority_element([1, 1, 1, 2, 2, 2, 2, 2]))
    print(find_majority_element([3]))
    print(find_majority_element([1, 2]))
    print(find_majority_element([2, 1, 1]))
    print(find_majority_element([1, 2, 1]))
