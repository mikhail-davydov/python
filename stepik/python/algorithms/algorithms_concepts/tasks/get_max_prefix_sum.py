def get_max_prefix_sum(nums: list[int]) -> int:
    curr_sum = nums[0]
    sums = [curr_sum]

    for i in range(1, len(nums)):
        curr_sum = curr_sum + nums[i]
        sums.append(curr_sum)

    return max(sums)


if __name__ == '__main__':
    print(get_max_prefix_sum(([2, 4, 1, 3])))  # префикс с наибольшей суммой: [2, 4, 1, 3]
    print(get_max_prefix_sum(([2, 4, -1, -3])))  # префикс с наибольшей суммой: [2, 4]
    print(get_max_prefix_sum(([-2, 4, 1, -3])))  # префикс с наибольшей суммой: [-2, 4, 1]


# alt

def get_max_prefix_sum(nums):
    maximal_sum = current_sum = nums[0]
    for i in range(1, len(nums)):
        current_sum += nums[i]
        maximal_sum = max(maximal_sum, current_sum)
    return maximal_sum
