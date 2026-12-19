def check_letters(s: str) -> str:
    zero_idx = ord('a')
    result = ['0'] * 26
    s = s.lower()

    for c in s:
        current_idx = ord(c) - zero_idx
        if 0 <= current_idx <= 25:
            result[current_idx] = '1'

    return ''.join(result)


if __name__ == '__main__':
    print(check_letters('ABcd'))
    print(check_letters('A-Z'))
    print(check_letters('b*e*e*g*e*e*k'))
    print(check_letters('a'))

# alt
from string import ascii_lowercase


def check_letters(s):
    s = s.lower()
    return ''.join('01'[c in s] for c in ascii_lowercase)
