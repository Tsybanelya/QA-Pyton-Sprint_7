import pytest
import requests
from data import Orders
from endpoints import Endpoints
from urls import Url


class TestCreateOrder:
    @pytest.mark.parametrize('color', [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
    def test_create_order_with_different_colors_success(self, order_data, color):
        """Тест создания заказа с разными цветами"""
        response = order_data(color)
        
        assert response.status_code == 201
        assert "track" in response.json()

    def test_create_order_contains_track(self, create_and_cancel_order):
        """Тест, что тело ответа содержит track"""
        track_id = create_and_cancel_order
        assert track_id is not None