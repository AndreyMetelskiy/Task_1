# tests/test_burger.py
from unittest.mock import Mock
import pytest
from praktikum.burger import Burger 


class TestBurger:

    def test_init_burger_has_empty_ingredients_and_no_bun(self):
        """Проверка начального состояния бургера при создании."""
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns_sets_correct_bun(self):
        """Проверка установки булочки."""
        burger = Burger()
        mock_bun = Mock()
        
        burger.set_buns(mock_bun)
        
        assert burger.bun == mock_bun

    def test_add_ingredient_adds_item_to_list(self):
        """Проверка добавления ингредиента."""
        burger = Burger()
        mock_ingredient = Mock()
        
        burger.add_ingredient(mock_ingredient)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient

    def test_remove_ingredient_removes_correct_item(self):
        """Проверка удаления ингредиента по индексу."""
        burger = Burger()
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        
        burger.remove_ingredient(0)
        
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == mock_ingredient_2

    def test_move_ingredient_changes_position(self):
        """Проверка перемещения ингредиента в списке."""
        burger = Burger()
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        
        # Меняем местами первый и второй ингредиенты
        burger.move_ingredient(0, 1)
        
        assert burger.ingredients[0] == mock_ingredient_2
        assert burger.ingredients[1] == mock_ingredient_1

    def test_get_price_calculates_total_cost(self):
        """Проверка расчета стоимости бургера (2 булочки + ингредиенты)."""
        burger = Burger()
        
        # Создаем мок булочки и задаем возвращаемое значение для метода get_price
        mock_bun = Mock()
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        
        # Создаем моки ингредиентов с их стоимостью
        mock_ingredient_1 = Mock()
        mock_ingredient_1.get_price.return_value = 50.0
        mock_ingredient_2 = Mock()
        mock_ingredient_2.get_price.return_value = 30.0
        
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        
        # Ожидаемая стоимость: (100.0 * 2) + 50.0 + 30.0 = 280.0
        assert burger.get_price() == 280.0
        
        # Проверяем, что методы моков вызывались корректно
        mock_bun.get_price.assert_called_once()
        mock_ingredient_1.get_price.assert_called_once()
        mock_ingredient_2.get_price.assert_called_once()

    def test_get_receipt_returns_formatted_string(self):
        """Проверка генерации чека с использованием моков."""
        burger = Burger()
        
        # Настраиваем мок булочки
        mock_bun = Mock()
        mock_bun.get_name.return_value = "Флюоресцентная булка"
        mock_bun.get_price.return_value = 100.0
        burger.set_buns(mock_bun)
        
        # Настраиваем мок ингредиента
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = "SAUCE"
        mock_ingredient.get_name.return_value = "Соус фирменный"
        mock_ingredient.get_price.return_value = 40.0
        burger.add_ingredient(mock_ingredient)
        
        expected_receipt = (
            "(==== Флюоресцентная булка ====)\n"
            "= sauce Соус фирменный =\n"
            "(==== Флюоресцентная булка ====)\n\n"
            "Price: 240.0"
        )
        
        assert burger.get_receipt() == expected_receipt
