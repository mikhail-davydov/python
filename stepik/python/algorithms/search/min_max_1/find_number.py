def find_number(nums: list[int]) -> int:
    count_list = [0] * (max(nums) + 1)

    for num in nums:
        count_list[num] += 1

    for i in range(len(count_list) - 1, -1, -1):
        if i == count_list[i] and i != 0:
            return i

    return -1


if __name__ == '__main__':
    print(find_number([1, 2, 2, 3, 3, 3, 4, 4, 4, 4]))

    data = [2, 3, 4, 5]
    print(find_number(data))

    data = [1]
    print(find_number(data))

# alt
from collections import Counter
from operator import eq


def find_number(nums):
    counter = Counter(nums)
    result = (item[0] for item in counter.items() if eq(*item))
    return max(result, default=-1)


# alt
def find_number(nums):
    counts = Counter(nums)
    result = -1
    for num, count in counts.items():
        if num == count:
            result = max(result, num)
    return result
