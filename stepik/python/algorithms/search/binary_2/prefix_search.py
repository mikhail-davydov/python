def compare(s: str, prefix: str) -> int:
    if len(s) < len(prefix):
        return -1
    for i in range(len(prefix)):
        if s[i] < prefix[i]:
            return -1
        if s[i] > prefix[i]:
            return 1
    return 0


def prefix_search(strings: list[str], prefix: str) -> str | None:
    left, right = 0, len(strings) - 1
    min_item = None
    while left <= right:
        middle = left + (right - left) // 2
        item = strings[middle]

        if compare(item, prefix) < 0:
            left = middle + 1
        elif compare(item, prefix) > 0:
            right = middle - 1
        else:
            min_item = item
            right = middle - 1

    return min_item


if __name__ == "__main__":
    print(prefix_search(["bee", "data", "date", "geek", "python"], "da"))  # data
    print(prefix_search(["bee"], "bee"))  # bee
    print(prefix_search(["01", "100", "12", "13"], "1"))  # 100


# alt
def prefix_search(strings, prefix):
    left, right = 0, len(strings) - 1
    while left <= right:
        middle = (left + right) // 2
        elem = strings[middle]
        if elem < prefix:
            left = middle + 1
        else:
            right = middle - 1

    if left < len(strings) and strings[left].startswith(prefix):
        return strings[left]
    return None


# alt
def prefix_search(strings, prefix):
    left, right = 0, len(strings) - 1
    res = None
    while left <= right:
        mid = (left + right) // 2
        if strings[mid].startswith(prefix):
            res = strings[mid]
            right = mid - 1
        elif prefix > strings[mid]:
            left = mid + 1
        else:
            right = mid - 1
    return res
