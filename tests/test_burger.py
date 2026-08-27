from unittest.mock import Mock

import pytest

from praktikum.ingredient import Ingredient


class TestBurger:

    def test_new_burger_has_no_bun_and_no_ingredients(self, burger):
        assert burger.bun is None and burger.ingredients == []

    def test_set_buns_sets_bun(self, burger, bun_mock):
        burger.set_buns(bun_mock)
        assert burger.bun == bun_mock

    def test_add_ingredient_adds_ingredient_to_list(self, burger, sauce_mock):
        burger.add_ingredient(sauce_mock)
        assert burger.ingredients == [sauce_mock]

    def test_add_ingredient_keeps_order(self, burger, sauce_mock, filling_mock):
        burger.add_ingredient(sauce_mock)
        burger.add_ingredient(filling_mock)
        assert burger.ingredients == [sauce_mock, filling_mock]

    @pytest.mark.parametrize('index, expected_order', [
        (0, [1, 2]),
        (1, [0, 2]),
        (2, [0, 1]),
    ])
    def test_remove_ingredient_removes_ingredient_by_index(
            self, burger, three_ingredients, index, expected_order):
        for ingredient in three_ingredients:
            burger.add_ingredient(ingredient)

        burger.remove_ingredient(index)

        assert burger.ingredients == [three_ingredients[i] for i in expected_order]

    @pytest.mark.parametrize('index, new_index, expected_order', [
        (0, 2, [1, 2, 0]),
        (2, 0, [2, 0, 1]),
        (0, 1, [1, 0, 2]),
        (1, 1, [0, 1, 2]),
    ])
    def test_move_ingredient_changes_order(
            self, burger, three_ingredients, index, new_index, expected_order):
        for ingredient in three_ingredients:
            burger.add_ingredient(ingredient)

        burger.move_ingredient(index, new_index)

        assert burger.ingredients == [three_ingredients[i] for i in expected_order]

    @pytest.mark.parametrize('bun_price, ingredient_prices, expected_price', [
        (100.0, [], 200.0),
        (100.0, [50.0], 250.0),
        (200.0, [50.0, 100.0], 550.0),
    ])
    def test_get_price_returns_double_bun_price_plus_ingredients(
            self, burger, bun_price, ingredient_prices, expected_price):
        bun = Mock()
        bun.get_price.return_value = bun_price
        burger.set_buns(bun)

        for price in ingredient_prices:
            ingredient = Mock(spec=Ingredient)
            ingredient.get_price.return_value = price
            burger.add_ingredient(ingredient)

        assert burger.get_price() == expected_price

    def test_get_price_calls_bun_and_ingredient_get_price(self, burger, bun_mock, sauce_mock):
        burger.set_buns(bun_mock)
        burger.add_ingredient(sauce_mock)

        burger.get_price()

        bun_mock.get_price.assert_called_once()
        sauce_mock.get_price.assert_called_once()

    def test_get_receipt_returns_expected_text(self, burger, bun_mock, sauce_mock):
        burger.set_buns(bun_mock)
        burger.add_ingredient(sauce_mock)

        expected = (
            '(==== black bun ====)\n'
            '= sauce hot sauce =\n'
            '(==== black bun ====)\n\n'
            'Price: 250.0'
        )

        assert burger.get_receipt() == expected

    def test_get_receipt_without_ingredients_returns_only_buns_and_price(self, burger, bun_mock):
        burger.set_buns(bun_mock)

        expected = (
            '(==== black bun ====)\n'
            '(==== black bun ====)\n\n'
            'Price: 200.0'
        )

        assert burger.get_receipt() == expected

    def test_get_receipt_lowercases_ingredient_type(self, burger, bun_mock, filling_mock):
        burger.set_buns(bun_mock)
        burger.add_ingredient(filling_mock)

        assert '= filling cutlet =' in burger.get_receipt()