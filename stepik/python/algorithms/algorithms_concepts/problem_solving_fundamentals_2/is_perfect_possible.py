def is_perfect_possible(key: list[str], answer: list[str]) -> bool:
    result = []
    for i, _ in enumerate(key):
        if key[i] != '*':
            result.append(key[i] == answer[i])
    return sum(result) == 0 or all(result)


if __name__ == '__main__':
    print(is_perfect_possible(['A', 'B', 'C', '*', '*'], ['A', 'B', 'C', 'D', 'E']))
    print(is_perfect_possible(['A', 'B', 'C', '*', '*'], ['D', 'E', 'F', 'A', 'B']))
    print(is_perfect_possible(['A', 'B', 'B', '*', '*'], ['A', 'B', 'C', 'A', 'B']))


# alt

def is_perfect_possible(key, answers):
    result = [k == a for k, a in zip(key, answers) if k != '*']
    return all(result) or not any(result)
