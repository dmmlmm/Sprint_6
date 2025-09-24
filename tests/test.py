import sys
print(sys.path)  # Вывод пути для диагностики

from order_page import BasePage

def test_import():
    assert BasePage is not None