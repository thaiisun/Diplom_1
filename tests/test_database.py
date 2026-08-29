from praktikum.bun import Bun
from praktikum.database import Database
from praktikum.ingredient import Ingredient


class TestDatabase:

    def test_available_buns_returns_three_buns(self):
        buns = Database().available_buns()
        assert len(buns) == 3 and all(isinstance(bun, Bun) for bun in buns)

    def test_available_buns_returns_expected_names_and_prices(self):
        buns = Database().available_buns()
        actual = [(bun.get_name(), bun.get_price()) for bun in buns]
        assert actual == [('black bun', 100), ('white bun', 200), ('red bun', 300)]

    def test_available_ingredients_returns_six_ingredients(self):
        ingredients = Database().available_ingredients()
        assert len(ingredients) == 6 and all(isinstance(i, Ingredient) for i in ingredients)

    def test_available_ingredients_returns_expected_names_and_types(self):
        ingredients = Database().available_ingredients()
        actual = [(i.get_type(), i.get_name(), i.get_price()) for i in ingredients]
        assert actual == [
            ('SAUCE', 'hot sauce', 100),
            ('SAUCE', 'sour cream', 200),
            ('SAUCE', 'chili sauce', 300),
            ('FILLING', 'cutlet', 100),
            ('FILLING', 'dinosaur', 200),
            ('FILLING', 'sausage', 300),
        ]