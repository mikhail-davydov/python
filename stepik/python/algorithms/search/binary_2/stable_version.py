def is_stable_version(x: int) -> bool:
    return x <= 42


def find_unstable_version(latest_version: int) -> int:
    left, right = 1, latest_version

    while left <= right:
        version = left + (right - left) // 2
        if is_stable_version(version):
            left = version + 1
        else:
            right = version - 1

    return left


if __name__ == "__main__":
    n = int(input())
    print(find_unstable_version(n))
