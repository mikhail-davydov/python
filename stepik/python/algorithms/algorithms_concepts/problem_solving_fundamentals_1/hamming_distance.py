def hamming_distance(s1: str, s2: str) -> int:
    distance = 0
    i = 0
    while i < len(s1):
        if s1[i] != s2[i]:
            distance += 1
        i += 1

    return distance


if __name__ == '__main__':
    print(hamming_distance('abbcace', 'abacacc'))
    print(hamming_distance('beegeek', 'beegeek'))
    print(hamming_distance('abcd', 'efgh'))


# alt

def hamming_distance(s1, s2):
    return sum(l1 != l2 for l1, l2 in zip(s1, s2))
