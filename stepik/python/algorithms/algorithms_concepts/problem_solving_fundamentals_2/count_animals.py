def count_animals(heads: int, legs: int) -> tuple[int, int] | None:
    rabbits = (legs - 2 * heads) // 2
    ducks = heads - rabbits

    if legs % 2 != 0 or rabbits < 0 or ducks < 0:
        return None

    return ducks, rabbits


if __name__ == '__main__':
    print(count_animals(2, 6))
    print(count_animals(10, 20))
    print(count_animals(6, 24))
    print(count_animals(1, 1))


# alt

def count_animals(heads, legs):
    d = heads * 2 - legs / 2
    r = heads - d
    if d < 0 or r < 0 or not d.is_integer():
        return None
    return int(d), int(r)
