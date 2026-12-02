from unittest.mock import Mock

mock_func = Mock()
mock_func(1, 2)
mock_func(3, a=4)

print(mock_func.call_args_list)  # Вывод: [call(1, 2), call(3, a=4)]
mock_func.assert_called_with(3, a=4)  # Проверяем последний вызов
mock_func.assert_called_once_with(3, a=4)  # Ошибка: было два вызова
