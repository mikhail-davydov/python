def parse_max(s: str) -> int:
    max_digit = -1
    current: list[str] = []
    for ch in s:
        if ch.isdigit():
            current.append(ch)
            current_int = int(''.join(current)) if current else -1
            max_digit = max(max_digit, current_int)
        else:
            current = []

    return max_digit


if __name__ == '__main__':
    print(parse_max('100klh564abc365bg'))
    print(parse_max('abcdefg'))
    print(parse_max('0'))

# alt

import re


def parse_max(line):
    nums = re.findall(r'\d+', line)
    if nums:
        return max(map(int, nums))
    return -1
