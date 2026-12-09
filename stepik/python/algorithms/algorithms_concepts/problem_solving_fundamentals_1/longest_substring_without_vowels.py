VOWELS = ['a', 'e', 'i', 'o', 'u']


def longest_substring_without_vowels(s: str) -> int:
    counter = 0
    max_counts = 0
    for ch in s:
        if ch in VOWELS:
            max_counts = max(max_counts, counter)
            counter = 0
        else:
            counter += 1

    return max(max_counts, counter)


if __name__ == '__main__':
    print(longest_substring_without_vowels('abcdefg'))  # bcd
    print(longest_substring_without_vowels('bcdgf'))  # bcdgf
    print(longest_substring_without_vowels('aeiou'))  # согласных букв нет

# alt

import re


def longest_substring_without_vowels(s):
    vowels = r'[aeiou]'
    max_consonant = max(re.split(vowels, s), key=len)
    return len(max_consonant)
