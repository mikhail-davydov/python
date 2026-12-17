def find_number(nums: list[int]) -> int:
    for i in range(1, len(nums), 2):
        if nums[i] != nums[i - 1]:
            return nums[i - 1]

    return nums[-1]


if __name__ == '__main__':
    print(find_number([1, 1, 2, 3, 3]))
    print(find_number([1, 1, 5, 5, 40, 60, 60]))
    print(find_number([1, 2, 2, 3, 3]))
    print(find_number([1, 1, 2, 2, 3, 3, 4]))

# alt
from itertools import batched


def find_number(nums):
    num = nums.pop()
    pairs = batched(nums, n=2)
    for left_num, right_num in pairs:
        if left_num != right_num:
            return left_num
    return num


# alt
def find_number(nums):
    res = 0
    for n in nums:
        res ^= n
    return res
