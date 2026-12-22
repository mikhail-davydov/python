def max_sum(pairs: list[tuple[int, int]]) -> float | int:
    total = 0
    # Две наименьшие потери для остатков 1 и 2 от деления на 3
    inf = float('inf')
    best = [inf, inf, inf, inf]

    for first, second in pairs:
        if first >= second:
            high, low = first, second
        else:
            high, low = second, first
        total += high

        loss = high - low
        rem = loss % 3
        if rem:
            i = 0 if rem == 1 else 2
            if loss < best[i]:
                best[i + 1] = best[i]
                best[i] = loss
            elif loss < best[i + 1]:
                best[i + 1] = loss

    if total % 3:
        return total

    losses = [
        loss for loss in (best[0], best[2], best[0] + best[1], best[2] + best[3])
        if loss < inf
    ]

    return total - min(losses) if losses else -1


if __name__ == '__main__':
    print(max_sum([(1, 4), (2, 3), (2, 4), (5, 9)]))  # 4 + 3 + 4 + 9 = 20
    print(max_sum([(1, 4), (2, 3), (2, 4), (5, 5)]))  # 4 + 3 + 4 + 5 = 16
    print(max_sum([(2, 2), (2, 2), (2, 2), (2, 2)]))  # 2 + 2 + 2 + 2 = 8
    print(max_sum([(1, 4), (5, 5), (1, 4), (5, 2)]))  # любая сумма кратна трем


# alt
def max_sum(pairs):
    sm_max = sum(max(i) for i in pairs)
    if sm_max % 3 != 0:
        return sm_max

    result = float('-inf')
    for i, j in pairs:
        a = sm_max - abs(i - j)
        if a % 3 != 0 and a > result:
            result = a
    return max(-1, result)
