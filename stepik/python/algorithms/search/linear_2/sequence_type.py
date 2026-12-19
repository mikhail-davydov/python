def sequence_type(nums: list[int]) -> str:
    constant = True
    ascending = True
    weak_ascending = True
    descending = True
    weak_descending = True

    for i in range(1, len(nums)):
        prev, curr = nums[i - 1], nums[i]
        if prev != curr:
            constant = False
        if prev >= curr:
            ascending = False
        if prev > curr:
            weak_ascending = False
        if prev <= curr:
            descending = False
        if prev < curr:
            weak_descending = False

    if constant:
        return 'CONSTANT'
    if ascending:
        return 'ASCENDING'
    if weak_ascending:
        return 'WEAKLY ASCENDING'
    if descending:
        return 'DESCENDING'
    if weak_descending:
        return 'WEAKLY DESCENDING'
    return 'RANDOM'


if __name__ == '__main__':
    print(sequence_type([1, 1, 1, 1, 1]))
    print(sequence_type([1, 2, 3, 4, 5]))
    print(sequence_type([1, 1, 2, 2, 3]))
    print(sequence_type([5, 4, 3, 2, 1]))
    print(sequence_type([5, 5, 4, 4, 3]))
    print(sequence_type([1, 3, -2, 5, -4]))