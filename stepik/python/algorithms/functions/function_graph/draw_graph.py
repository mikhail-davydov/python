def draw_graph(func):
    width = 27

    # При выполнении через exec() рекурсивная функция может не найти себя
    # в глобальном пространстве имён. Регистрируем её, чтобы рекурсия работала.
    name = getattr(func, '__name__', None)
    namespace = getattr(func, '__globals__', None)
    if name and namespace is not None and namespace.get(name) is not func:
        namespace[name] = func

    marks = {}
    for x in range(1, 10):
        y = func(x)
        if 1 <= y <= 9:
            marks.setdefault(y, []).append(x)

    lines = ['y ^']
    for y in range(9, 0, -1):
        row = [' '] * width
        for x in marks.get(y, []):
            row[2 + 3 * (x - 1)] = '*'
        lines.append(f'{y} |' + ''.join(row))

    lines.append('  +' + '-' * width + ' > x')
    lines.append('     ' + '  '.join(str(x) for x in range(1, 10)))

    print('\n'.join(lines))


if __name__ == '__main__':
    draw_graph(lambda x: x)
