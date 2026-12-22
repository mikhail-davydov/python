def max_value(strings: list[str]) -> int:
    max_string_value = 0

    for string in strings:
        if string.isdigit():
            string_value = int(string)
            max_string_value = max(string_value, max_string_value)
        else:
            max_string_value = max(len(string), max_string_value)

    return max_string_value


if __name__ == '__main__':
    print(max_value(['5', 't1m', '4', 'b33g33k', '2']))
    print(max_value(['7', '10', '13', '4', '2']))
    print(max_value(['01', '001', '1', '0001']))
    print(max_value(['0000']))


# alt
def max_value(strings: list[str | int]) -> int:
    return max(map(lambda x: int(x) if x.isdigit() else len(x), strings))
