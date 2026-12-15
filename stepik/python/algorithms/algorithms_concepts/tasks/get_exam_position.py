def get_exam_position(n, k):
    if k % 2 == 1:
        return (k + 1) // 2
    else:
        return k // 2 + (n + 1) // 2


if __name__ == '__main__':
    print(get_exam_position(10, 1))  # очередность: 1
    print(get_exam_position(10, 7))  # очередность: 4
    print(get_exam_position(10, 6))  # очередность: 8


# alt

def get_exam_position(n, k):
    if k % 2 != 0:
        return (k + 1) // 2
    return k // 2 + (n + 1) // 2
