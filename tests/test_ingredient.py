import pytest

from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestIngredient:

    @pytest.mark.parametrize('ingredient_type', [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_get_type_returns_type(self, ingredient_type):
        assert Ingredient(ingredient_type, 'hot sauce', 100.0).get_type() == ingredient_type

    @pytest.mark.parametrize('name', ['hot sauce', 'cutlet', ''])
    def test_get_name_returns_name(self, name):
        assert Ingredient(INGREDIENT_TYPE_SAUCE, name, 100.0).get_name() == name

    @pytest.mark.parametrize('price', [100.0, 0, 0.5, 999999.99])
    def test_get_price_returns_price(self, price):
        assert Ingredient(INGREDIENT_TYPE_SAUCE, 'hot sauce', price).get_price() == price