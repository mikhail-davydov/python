from unittest.mock import Mock

# sequence
mock_func = Mock()
mock_func.side_effect = [1, 2, 3]
print(mock_func())  # Вывод: 1
print(mock_func())  # Вывод: 2
print(mock_func())  # Вывод: 3

# exception
mock_func = Mock()
mock_func.side_effect = ValueError("Invalid input")
try:
    mock_func()
except ValueError as e:
    print(e)  # Вывод: Invalid input
