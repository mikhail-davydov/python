def find_peaks(nums: list[int]) -> int:
    count = 0

    for i in range(2, len(nums)):
        if nums[i - 2] < nums[i - 1] and nums[i - 1] > nums[i]:
            count += 1

    return count


if __name__ == '__main__':
    print(find_peaks([16, 7, 18, 12, 13, 11, 19, 9, 10, 6]))  # 18, 13, 19 и 10
    print(find_peaks([1, -1, 1, -2, 2, -2, -3, 3, -3]))  # 1, 2, 3
    print(find_peaks([3, 1, 3]))
    print(find_peaks([3, 1, 0]))
    print(find_peaks([1, 3, 2]))  # 3


# alt
def find_peaks(nums):
    return sum(nums[i - 1] < nums[i] > nums[i + 1] for i in range(1, len(nums) - 1))
