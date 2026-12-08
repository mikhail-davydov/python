def mid_num(a, b, c):
    lst = sorted((a, b, c))
    return lst[1]


if __name__ == '__main__':
    print(mid_num(1, 2, 3))
