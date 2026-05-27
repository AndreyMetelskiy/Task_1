import pytest
from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:

    def test_database_initialization_buns_count(self):
        """Проверка, что база данных инициализирует ровно 3 булочки."""
        db = Database()
        assert len(db.buns) == 3

    def test_database_initialization_ingredients_count(self):
        """Проверка, что база данных инициализирует ровно 6 ингредиентов."""
        db = Database()
        assert len(db.ingredients) == 6

    def test_available_buns_returns_all_buns(self):
        """Проверка метода available_buns() и содержимого списка булочек."""
        db = Database()
        buns = db.available_buns()
        
        assert len(buns) == 3
        # Проверяем конкретные названия добавленных булочек для надежности
        assert buns[0].get_name() == "black bun"
        assert buns[1].get_name() == "white bun"
        assert buns[2].get_name() == "red bun"

    @pytest.mark.parametrize(
        "index, expected_type, expected_name, expected_price",
        [
            (0, INGREDIENT_TYPE_SAUCE, "hot sauce", 100),
            (1, INGREDIENT_TYPE_SAUCE, "sour cream", 200),
            (2, INGREDIENT_TYPE_SAUCE, "chili sauce", 300),
            (3, INGREDIENT_TYPE_FILLING, "cutlet", 100),
            (4, INGREDIENT_TYPE_FILLING, "dinosaur", 200),
            (5, INGREDIENT_TYPE_FILLING, "sausage", 300),
        ]
    )
    def test_available_ingredients_returns_correct_data(self, index, expected_type, expected_name, expected_price):
        """Параметризованная проверка структуры и данных всех доступных ингредиентов."""
        db = Database()
        ingredients = db.available_ingredients()
        
        target_ingredient = ingredients[index]
        
        assert target_ingredient.get_type() == expected_type
        assert target_ingredient.get_name() == expected_name
        assert target_ingredient.get_price() == expected_price
