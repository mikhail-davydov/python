from collections import Counter


def one_truth(flags: list[bool]) -> bool:
    counter = Counter(flags)
    return counter.get(True, 0) == 1


if __name__ == '__main__':
    print(one_truth([True, False, False]))
    print(one_truth([True, False, True]))
    print(one_truth([True]))


# alt

def one_truth(flags):
    return sum(flags) == 1
