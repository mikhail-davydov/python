import math


def quadratic_intersections(a1, b1, c1, a2, b2, c2):
    a = a1 - a2
    b = b1 - b2
    c = c1 - c2

    if a == 0:
        if b == 0:
            return set()
        roots = {-c / b}
    else:
        discriminant = b ** 2 - 4 * a * c
        if discriminant < 0:
            return set()
        if discriminant == 0:
            roots = {-b / (2 * a)}
        else:
            sqrt_discriminant = math.sqrt(discriminant)
            roots = {
                (-b - sqrt_discriminant) / (2 * a),
                (-b + sqrt_discriminant) / (2 * a),
            }

    intersections = set()
    for x in roots:
        x += 0.0  # normalizes -0.0 to 0.0
        y = a1 * x ** 2 + b1 * x + c1
        intersections.add((x, y + 0.0))

    return intersections


if __name__ == '__main__':
    print(quadratic_intersections(1, -2, 1, -1, -1, 7))


# alt

def quadratic_intersections(a1, b1, c1, a2, b2, c2) -> set[tuple[float, float]]:
    a, b, c = a1 - a2, b1 - b2, c1 - c2
    if a:
        d = b ** 2 - 4 * a * c
        root = {(-b - d ** 0.5) / 2 / a, (-b + d ** 0.5) / 2 / a} if d >= 0 else set()
    elif b:
        root = {-c / b}
    else:
        root = set()
    return {(x, a1 * x ** 2 + b1 * x + c1) for x in root}


# alt

def solve(a, b, c):
    if not a:
        return {-c / b} if b else set()
    if (d := b * b - 4 * a * c) > 0:
        return {
            (-b - d ** 0.5) / (2 * a),
            (-b + d ** 0.5) / (2 * a)
        }
    return set() if d else {-b / (2 * a)}


def quadratic_intersections(a1, b1, c1, a2, b2, c2):
    x_set = solve(a1 - a2, b1 - b2, c1 - c2)
    if not x_set:
        return x_set
    f = lambda x: (a1 * x + b1) * x + c1
    return {(x, f(x)) for x in x_set}
