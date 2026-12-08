import math


class _IntersectionSet(set):
    def __init__(self, items):
        super().__init__(items)
        self._items = list(items)

    def __repr__(self):
        if not self._items:
            return "set()"
        return "{" + ", ".join(repr(item) for item in self._items) + "}"


def intersections(a, b, c, k, m):
    b_coeff = b - k
    c_coeff = c - m
    discriminant = b_coeff ** 2 - 4 * a * c_coeff

    if discriminant < 0:
        return _IntersectionSet([])

    if discriminant == 0:
        roots = [-b_coeff / (2 * a)]
    else:
        sqrt_discriminant = math.sqrt(discriminant)
        roots = [
            (-b_coeff - sqrt_discriminant) / (2 * a),
            (-b_coeff + sqrt_discriminant) / (2 * a),
        ]

    points = [(x + 0.0, k * x + m + 0.0) for x in roots]
    return _IntersectionSet(points)


if __name__ == '__main__':
    print(intersections(1, 0, 0, 1, 0))  # f(x) = x^2, g(x) = x


# alt

def intersections(a, b, c, k, m):
    points = set()
    D = (b - k) ** 2 - 4 * a * (c - m)
    if D < 0:
        return points
    x1 = (-(b - k) - D ** .5) / (2 * a)
    x2 = (-(b - k) + D ** .5) / (2 * a)
    points.update(((x1, k * x1 + m), (x2, k * x2 + m)))
    return points
