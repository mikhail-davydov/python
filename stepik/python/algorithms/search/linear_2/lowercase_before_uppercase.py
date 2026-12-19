def lowercase_before_uppercase(s: str) -> bool:
    seen_upper = False
    for ch in s:
        if ch.isupper():
            seen_upper = True
        elif seen_upper:
            return False
    return True


if __name__ == '__main__':
    print(lowercase_before_uppercase('beeGEEK'))
    print(lowercase_before_uppercase('BEEgeek'))
    print(lowercase_before_uppercase('BeeGeek'))
    print(lowercase_before_uppercase('beegeek'))
    print(lowercase_before_uppercase('BEEGEEK'))


# alt
def lowercase_before_uppercase(letters):
    for i in range(len(letters) - 1):
        if letters[i].isupper() and letters[i + 1].islower():
            return False
    return True
