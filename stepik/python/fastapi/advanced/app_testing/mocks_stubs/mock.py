from unittest.mock import Mock, MagicMock

# Создаём обычный Mock
mock_obj = Mock()
mock_obj.calculate.return_value = 42

print(mock_obj.calculate())  # Вывод: 42
mock_obj.calculate.assert_called_once()  # Проверяем, что метод вызывался один раз

# Создаём MagicMock для имитации объекта с магическими методами
magic_mock = MagicMock()
magic_mock.__len__.return_value = 5
print(len(magic_mock))  # Вывод: 5
