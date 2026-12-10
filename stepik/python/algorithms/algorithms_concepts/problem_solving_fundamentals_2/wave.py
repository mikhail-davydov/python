def wave(nums: list[int]) -> list[int]:
    for i in range(0, len(nums) - 1, 2):
        nums[i], nums[i + 1] = nums[i + 1], nums[i]
    return nums


if __name__ == '__main__':
    data = [1, 2, 3, 4, 5]
    wave(data)
    print(data)
