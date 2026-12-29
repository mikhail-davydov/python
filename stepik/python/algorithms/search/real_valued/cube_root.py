def cube_root(num: int) -> float:
    low, high = 1, num
    epsilon = 1e-5

    while high - low >= epsilon:
        mid = (low + high) / 2
        target = mid ** 3

        if target == num:
            return mid

        if target < num:
            low = mid
        else:
            high = mid

    return low


if __name__ == '__main__':
    print(cube_root(8))
    print(cube_root(125))
    print(cube_root(100))
