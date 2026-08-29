from unittest.mock import Mock

import pytest

from praktikum.bun import Bun
from praktikum.burger import Burger
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def bun_mock():
    bun = Mock(spec=Bun)
    bun.get_name.return_value = 'black bun'
    bun.get_price.return_value = 100.0
    return bun


@pytest.fixture
def sauce_mock():
    sauce = Mock(spec=Ingredient)
    sauce.get_name.return_value = 'hot sauce'
    sauce.get_price.return_value = 50.0
    sauce.get_type.return_value = INGREDIENT_TYPE_SAUCE
    return sauce


@pytest.fixture
def filling_mock():
    filling = Mock(spec=Ingredient)
    filling.get_name.return_value = 'cutlet'
    filling.get_price.return_value = 200.0
    filling.get_type.return_value = INGREDIENT_TYPE_FILLING
    return filling


@pytest.fixture
def three_ingredients():
    ingredients = []
    for i in range(3):
        ingredient = Mock(spec=Ingredient)
        ingredient.get_name.return_value = f'ingredient_{i}'
        ingredient.get_price.return_value = 10.0
        ingredient.get_type.return_value = INGREDIENT_TYPE_FILLING
        ingredients.append(ingredient)
    return ingredients