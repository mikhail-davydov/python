def is_point_in_rectangle(point: tuple[int, int], rect: list[tuple[int, int]]) -> bool:
    x, y = point
    min_p, max_p = rect
    min_p_x, min_p_y = min_p
    max_p_x, max_p_y = max_p
    x_between = min_p_x < x < max_p_x
    y_between = min_p_y < y < max_p_y
    return x_between and y_between


if __name__ == '__main__':
    print(is_point_in_rectangle((2, 2), [(1, 1), (3, 4)]))


# alt

def is_point_in_rectangle(point, rectangle):
    x, y = point
    (left_x, left_y), (right_x, right_y) = rectangle
    return left_x < x < right_x and left_y < y < right_y
