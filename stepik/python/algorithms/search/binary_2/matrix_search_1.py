def search_in_row(data: list[int], target: int) -> bool:
    left, right = 0, len(data) - 1

    while left <= right:
        middle = left + (right - left) // 2
        item = data[middle]
        if item == target:
            return True
        if item < target:
            left = middle + 1
        else:
            right = middle - 1

    return False


def matrix_search(matrix: list[list[int]], target: int) -> bool:
    for row in matrix:
        if search_in_row(row, target):
            return True
    return False


if __name__ == '__main__':
    data = [[2, 4, 6],
            [1, 3, 5],
            [7, 8, 9]]

    print(matrix_search(data, 5))

    data = [[2, 4, 6],
            [1, 3, 5],
            [7, 8, 9]]

    print(matrix_search(data, 0))
