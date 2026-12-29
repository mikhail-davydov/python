def guess(num: int) -> str:
    if num > 42:
        return "Меньше"
    if num < 42:
        return "Больше"
    return "Отгадал!"


def exp_bi_search() -> int:
    right = 1

    while guess(right) == "Больше":
        right *= 2

    left = right // 2

    while left <= right:
        target = left + (right - left) // 2
        result = guess(target)
        match result:
            case "Больше":
                left = target + 1
            case "Меньше":
                right = target - 1
            case _:
                return target

    return -1


print(exp_bi_search())
