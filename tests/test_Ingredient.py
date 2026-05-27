import pytest
from praktikum.ingredient import Ingredient


class TestIngredient:

    @pytest.mark.parametrize(
        "ingredient_type, name, price",
        [
            ("SAUCE", "Chili", 100.50),        # Валидный соус
            ("FILLING", "Beef cutlet", 250.0), # Валидная начинка
            ("SAUCE", "", 0.0),                # Граничные значения названия и цены
            ("UNKNOWN", "Secret item", -10)    # Проверка обработки любых переданных данных
        ]
    )
    def test_ingredient_initialization(self, ingredient_type, name, price):
        """Проверка корректной инициализации полей объекта Ingredient."""
        ingredient = Ingredient(ingredient_type, name, price)
        
        assert ingredient.type == ingredient_type
        assert ingredient.name == name
        assert ingredient.price == price

    @pytest.mark.parametrize(
        "price, expected_price",
        [
            (50.0, 50.0),
            (0, 0),
            (-5.5, -5.5)
        ]
    )
    def test_get_price_returns_correct_value(self, price, expected_price):
        """Проверка метода get_price()."""
        ingredient = Ingredient("SAUCE", "Tomato", price)
        
        assert ingredient.get_price() == expected_price

    @pytest.mark.parametrize(
        "name, expected_name",
        [
            ("Sour cream", "Sour cream"),
            ("", ""),
            ("123", "123")
        ]
    )
    def test_get_name_returns_correct_value(self, name, expected_name):
        """Проверка метода get_name()."""
        ingredient = Ingredient("FILLING", name, 150)
        
        assert ingredient.get_name() == expected_name

    @pytest.mark.parametrize(
        "ingredient_type, expected_type",
        [
            ("SAUCE", "SAUCE"),
            ("FILLING", "FILLING"),
            ("", "")
        ]
    )
    def test_get_type_returns_correct_value(self, ingredient_type, expected_type):
        """Проверка метода get_type()."""
        ingredient = Ingredient(ingredient_type, "Cheese", 80)
        
        assert ingredient.get_type() == expected_type