def water_requirement(n: int) -> int:
    return n * (n + 1) + 1


if __name__ == '__main__':
    print(water_requirement(0))
    print(water_requirement(1))
    print(water_requirement(2))
