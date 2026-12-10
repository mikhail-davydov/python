def is_order(nums: list[int], strict: bool = True) -> bool:
    if strict:
        increasing = all(a < b for a, b in zip(nums, nums[1:]))
        decreasing = all(a > b for a, b in zip(nums, nums[1:]))
    else:
        increasing = all(a <= b for a, b in zip(nums, nums[1:]))
        decreasing = all(a >= b for a, b in zip(nums, nums[1:]))

    return increasing or decreasing


if __name__ == '__main__':
    print(is_order([1, 2, 3, 4, 5], strict=True))
    print(is_order([1, 2, 2, 3, 3]))
    print(is_order([1, 2, 3, 4, 5], strict=False))

# alt
from operator import ge, gt, le, lt


def is_order(numbers, strict=True):
    condition_asc, condition_desc = (lt, gt) if strict else (le, ge)
    is_asc = is_desc = True

    for i in range(len(numbers) - 1):
        if not condition_asc(numbers[i], numbers[i + 1]):
            is_asc = False
        if not condition_desc(numbers[i], numbers[i + 1]):
            is_desc = False

    return is_asc or is_desc


# alt
def is_order(nums, strict=True):
    if len(nums) == 1:
        return True

    is_ascending = True
    is_descending = True

    for i in range(len(nums) - 1):
        if strict:
            if nums[i] >= nums[i + 1]:
                is_ascending = False
            if nums[i] <= nums[i + 1]:
                is_descending = False
        else:
            if nums[i] > nums[i + 1]:
                is_ascending = False
            if nums[i] < nums[i + 1]:
                is_descending = False

    return is_ascending or is_descending


# alt
def is_order(nums, strict=True):
    if strict:
        return sorted(set(nums)) == nums or sorted(set(nums), reverse=True) == nums
    return sorted(nums) == nums or sorted(nums, reverse=True) == nums
