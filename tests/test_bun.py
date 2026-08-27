import pytest

from praktikum.bun import Bun


class TestBun:

    @pytest.mark.parametrize('name', ['black bun', 'white bun', 'red bun', ''])
    def test_get_name_returns_name(self, name):
        assert Bun(name, 100.0).get_name() == name

    @pytest.mark.parametrize('price', [100.0, 0, 0.5, 999999.99])
    def test_get_price_returns_price(self, price):
        assert Bun('black bun', price).get_price() == price