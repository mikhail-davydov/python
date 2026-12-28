from bisect import bisect_left


def special_list(nums: list[int]) -> bool:
    left, right = 0, len(nums)

    while left <= right:
        x = (left + right) // 2
        count = len(nums) - bisect_left(nums, x)

        if count == x:
            return True
        if count > x:
            left = x + 1
        else:
            right = x - 1

    return False


if __name__ == "__main__":
    print(special_list([1, 3, 5]))
    print(special_list([1, 1, 1]))
    print(special_list([1]))


# alt # O(log n)
def special_list(nums: list[int]) -> bool:
    start, end = 0, len(nums) - 1
    while start <= end:
        mid = start + (end - start) // 2
        diff = len(nums) - mid
        if nums[mid] >= diff and (mid == 0 or nums[mid - 1] < diff):
            return True
        if nums[mid] > diff:
            end = mid - 1
        else:
            start = mid + 1
    return False


# alt # O(n log n)
def bin_search(nums, val):
    left, right = 0, len(nums) - 1
    index = len(nums)
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] >= val:
            index = mid
            right = mid - 1
        else:
            left = mid + 1
    return index


def special_list(nums):
    n = len(nums)
    for x in range(1, n + 1):
        k = bin_search(nums, x)
        if n - k == x:
            return True
    return False
