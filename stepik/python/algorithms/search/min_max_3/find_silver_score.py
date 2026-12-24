def find_silver_score(scores: list[int]) -> int | float:
    gold_score = silver_score = -1
    for score in scores:
        if score > gold_score:
            gold_score, silver_score = score, gold_score
        elif score > silver_score and score != gold_score:
            silver_score = score

    return silver_score


if __name__ == '__main__':
    print(find_silver_score([40, 20, 30, 10, 20]))  # 40 – золото, 30 – серебро, остальные - бронза
    print(find_silver_score([5, 2, 5, 3, 3, 1]))  # 5 – золото, 3 – серебро, остальные - бронза
    print(find_silver_score([10, 10, 5, 5]))  # 10 – золото, 5 – серебро
