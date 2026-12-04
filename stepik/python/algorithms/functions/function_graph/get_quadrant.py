def get_quadrant(pair: tuple[int, int]) -> int | None:
    x, y = pair
    if x > 0:
        if y > 0:
            return 1
        if y < 0:
            return 4
    if x < 0:
        if y > 0:
            return 2
        if y < 0:
            return 3
    return None


if __name__ == '__main__':
    print(get_quadrant((3, 4)))


# alt

def get_quadrant(p):
    x, y = p
    if x == 0 or y == 0:
        return
    elif x > 0:
        return 1 if y > 0 else 4
    return 2 if y > 0 else 3
