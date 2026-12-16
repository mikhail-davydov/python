def max_consecutive_elements(s: str) -> int:
    n = len(s)
    if n in (0, 1):
        return n

    start = s[0]
    total = 1
    current = 1
    for i in range(1, n):
        if s[i] == start:
            current += 1
            total = max(total, current)
        else:
            start = s[i]
            current = 1

    return total


if __name__ == '__main__':
    print(max_consecutive_elements(''))
    print(max_consecutive_elements('python'))
    print(max_consecutive_elements('bee'))  # ee


# alt

def max_consecutive_elements(s):
    if not s:
        return 0

    max_count = cur_count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            cur_count += 1
        else:
            max_count = max(max_count, cur_count)
            cur_count = 1

    return max(max_count, cur_count)
