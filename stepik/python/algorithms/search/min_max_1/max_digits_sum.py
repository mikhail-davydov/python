def get_num_sum(num: int) -> int:
    total = 0
    while num:
        num, reminder = divmod(num, 10)
        total += reminder

    return total


def max_digits_sum(nums: list[int]) -> int | float:
    max_sum = 0
    max_num = float("-inf")

    for num in nums:
        num_sum = get_num_sum(abs(num))
        if num_sum > max_sum:
            max_sum = num_sum
            max_num = num
        if num_sum == max_sum:
            max_num = max(num, max_num)

    return max_num


if __name__ == '__main__':
    print(max_digits_sum([10, 15, 22, 27, 14, 25]))
    print(max_digits_sum([10, 15, 1, 51, 6, 11]))
    print(max_digits_sum([50, 0, 14, -2, 22, 41]))
    print(max_digits_sum([-10, 10]))


# alt
def sum_of_digits(number):
    number = abs(number)
    total_sum = 0
    while number:
        total_sum += number % 10
        number //= 10
    return total_sum


def max_digits_sum(nums):
    return max(nums, key=lambda num: (sum_of_digits(num), num))
