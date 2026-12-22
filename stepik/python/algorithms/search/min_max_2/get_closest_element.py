def get_closest_element(nums: list[int], target: int) -> int:
    closest = nums[0]
    diff = abs(target - closest)

    for num in nums:
        if num == target:
            return num
        current_diff = abs(target - num)
        if current_diff < diff:
            diff = current_diff
            closest = num
        elif current_diff == diff:
            closest = max(num, closest)

    return closest


if __name__ == '__main__':
    print(get_closest_element([1, 2, 3, 4], 5))
    print(get_closest_element([1, -1, 3], 0))
    print(get_closest_element([1], 5))


# alt
def get_closest_element(nums, target):
    return min(nums, key=lambda x: (abs(target - x), -x))
