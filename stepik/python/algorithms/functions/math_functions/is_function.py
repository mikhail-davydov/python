def is_function(pairs: list[tuple[int, int]]) -> bool:
    args_set = set()

    for pair in pairs:
        elem = pair[0]
        args_set.add(elem)

    return len(args_set) == len(pairs)


# alt

def is_function(pairs):
    return len(pairs) == len(dict(pairs))


if __name__ == '__main__':
    print(is_function([(1, 3), (2, 5), (3, 7)]))
