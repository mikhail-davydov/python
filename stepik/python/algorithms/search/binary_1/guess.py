def guess(num: int) -> str:
    if num == 42:
        return "Отгадал!"
    if num > 42:
        return "Меньше"
    return "Больше"


def guess_num_game():
    left, right = 0, 10 ** 10
    while left <= right:
        num = left + (right - left) // 2
        result = guess(num)

        if result == "Отгадал!":
            print(num)
            return

        if result == "Больше":
            left = num + 1
        else:
            right = num - 1


guess_num_game()

# alt
left, right = 0, 10_000_000_000
while True:  # тут гарантированно найдем число, так что зачем лишние проверки
    middle = left + (right - left) // 2
    match guess(middle):
        case "Больше":
            left = middle + 1
        case "Меньше":
            right = middle - 1
        case _:
            print(middle); break
