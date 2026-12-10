def letter_by_sum(letters: list[str]) -> str:
    total = sum(ord(ch) - ord('a') + 1 for ch in letters)
    return chr((total - 1) % 26 + ord('a'))


if __name__ == '__main__':
    print(letter_by_sum(['a', 'b']))              # 1 + 2 = 3
    print(letter_by_sum(['a', 'z']))              # 1 + 26 = 27
    print(letter_by_sum(['b']))                   # 2