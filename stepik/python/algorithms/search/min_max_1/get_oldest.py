def get_oldest(ages: dict[str, int]) -> str:
    oldest_name = ''
    oldest_age = -1

    for name in ages:
        if ages[name] == oldest_age:
            oldest_name = min(oldest_name, name)
        if ages[name] > oldest_age:
            oldest_name = name
            oldest_age = ages[name]

    return oldest_name


if __name__ == '__main__':
    print(get_oldest({'Тимур': 31, 'Валерий': 34, 'Артур': 24, 'Анастасия': 28, 'Антон': 21, 'Сослан': 27}))
    print(get_oldest({'Лариса': 35, 'Антон': 21, 'Сослан': 27, 'Тимур': 31, 'Артур': 41}))
    print(get_oldest({'Тимур': 31}))
    print(get_oldest({'Лариса': 18, 'Анастасия': 18}))


# alt
def get_oldest(ages):
    return min(ages, key=lambda x: (-ages[x], x))
