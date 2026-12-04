def linear_coefficients(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    k = (y2 - y1) / (x2 - x1)
    b = y1 - k * x1
    return k, b


if __name__ == '__main__':
    print(linear_coefficients((1, 2), (2, 3)))
