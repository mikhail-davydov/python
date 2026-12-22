def golden_pairs(pairs: list[tuple[int, int]]) -> int:
    count = 0

    for a, b in pairs:
        if 1.6 <= max(a, b) / min(a, b) <= 1.7:
            count += 1

    return count


if __name__ == '__main__':
    print(golden_pairs([(100, 165), (180, 100), (170, 100), (100, 160)]))
    print(golden_pairs([(1, 10), (10, 1), (2, 5), (7, 4)]))
    print(golden_pairs([(1, 1), (2, 2), (3, 3), (4, 4)]))
