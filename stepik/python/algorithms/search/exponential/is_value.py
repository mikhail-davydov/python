def is_value(values: list[int], target: int) -> bool:
    right = 1

    while values[right] > target:
        right *= 2

    left = right // 2

    while left <= right:
        mid = left + (right - left) // 2
        item = values[mid]

        if item == target:
            return True
        if item > target:
            left = mid + 1
        else:
            right = mid - 1

    return False
