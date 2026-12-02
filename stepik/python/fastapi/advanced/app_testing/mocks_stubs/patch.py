from unittest.mock import patch


def get_number():
    return 10


# Патчим функцию в текущем модуле
with patch("__main__.get_number", return_value=99):
    print(get_number())  # Вывод: 99

print(get_number())  # Вывод: 10 — оригинальная функция восстановлена
