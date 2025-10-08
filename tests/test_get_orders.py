import requests
from urls import Url
from endpoints import Endpoints


class TestGetOrders:
    def test_get_orders_list_returns_list(self):
        """Тест, что в тело ответа возвращается список заказов"""
        response = requests.get(f'{Url.BASE_URL}{Endpoints.get_orders_list}')
        
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)