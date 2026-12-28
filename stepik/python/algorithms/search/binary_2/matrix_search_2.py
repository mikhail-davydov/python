def matrix_search(matrix: list[list[int]], target: int) -> bool:
    left_row_idx, right_row_idx = 0, len(matrix) - 1
    target_row = None
    while target_row is None and left_row_idx <= right_row_idx:
        mid_row_idx = left_row_idx + (right_row_idx - left_row_idx) // 2
        row = matrix[mid_row_idx]

        if row[-1] < target:
            left_row_idx = mid_row_idx + 1
        elif row[0] > target:
            right_row_idx = mid_row_idx - 1
        else:
            target_row = row

    if target_row is None:
        return False

    left_item_idx, right_row_idx = 0, len(target_row) - 1
    while left_item_idx <= right_row_idx:
        mid_item_idx = left_item_idx + (right_row_idx - left_item_idx) // 2
        item = target_row[mid_item_idx]

        if item < target:
            left_item_idx = mid_item_idx + 1
        elif item > target:
            right_row_idx = mid_item_idx - 1
        else:
            return True

    return False


if __name__ == '__main__':
    data = [[1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]]

    print(matrix_search(data, 11)) # True

    data = [[14, 16, 55],
            [65, 66, 67],
            [68, 77, 88]]

    print(matrix_search(data, 1)) # False

    data = [[1]]

    print(matrix_search(data, 1)) # True
    
    
# alt
def matrix_search(matrix, target):
    n = len(matrix)
    left, right = 0, n * n - 1

    while left <= right:
        middle = (left + right) // 2
        middle_element = matrix[middle // n][middle % n]
        if target == middle_element:
            return True
        if target < middle_element:
            right = middle - 1
        else:
            left = middle + 1

    return False
