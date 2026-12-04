def on_one_line(p1, p2, p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    return (y2 - y1) * (x3 - x1) == (y3 - y1) * (x2 - x1)


if __name__ == '__main__':
    print(on_one_line((1, 1), (2, 2), (3, 3)))
