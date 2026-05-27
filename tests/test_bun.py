import pytest
from praktikum.bun import Bun

class TestBun:

    @pytest.mark.parametrize(
        "name, price",
        [
            ("Краторная булка", 100.50),  # Обычные валидные данные
            ("Черная дыра", 0.0),          # Граничное значение цены
            ("", -50.0),                   # Пустая строка и отрицательная цена
            ("Spécial Булочка №1", 9999)    # Спецсимволы и целое число в цене
        ]
    )
    def test_bun_initialization(self, name, price):
        """Проверка корректной инициализации объекта Bun."""
        bun = Bun(name, price)
        assert bun.name == name
        assert bun.price == price

    @pytest.mark.parametrize(
        "name, expected_name",
        [
            ("Булка с кунжутом", "Булка с кунжутом"),
            ("", ""),
            ("12345", "12345")
        ]
    )
    def test_get_name_returns_correct_value(self, name, expected_name):
        """Проверка метода get_name()."""
        bun = Bun(name, 100)
        assert bun.get_name() == expected_name

    @pytest.mark.parametrize(
        "price, expected_price",
        [
            (150.0, 150.0),
            (0, 0),
            (-10.5, -10.5)
        ]
    )
    def test_get_price_returns_correct_value(self, price, expected_price):
        """Проверка метода get_price()."""
        bun = Bun("Тестовая булка", price)
        assert bun.get_price() == expected_price